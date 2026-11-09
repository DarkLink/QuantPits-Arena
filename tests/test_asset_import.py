"""Bind external training inputs before importing any immutable assets."""
import json
import pickle
from types import SimpleNamespace

import pandas as pd
import pytest

from arena.contestants import lifecycle


@pytest.fixture
def import_source(tmp_path, monkeypatch):
    root=tmp_path/'arena'
    workspace=tmp_path/'source';workspace.mkdir()
    monkeypatch.setattr(lifecycle,'REPO_ROOT',root)
    records={};datasets={}
    for i in (1,2):
        key=f'recipe_{i}'
        folder=workspace/f'member_{i}';folder.mkdir()
        (folder/'model.pkl').write_bytes(pickle.dumps({'coefficient':i}))
        records[key]=dict(operation='train',status='ready',model_name=key,artifact_path=folder.name)
        datasets[key]=dict(klass='SyntheticDataset',kwargs=dict(
            handler={'kwargs':{'end_time':'2026-10-30','fit_end_time':'2026-03-31'}}))
    record_path=workspace/'records.json'
    record_path.write_text(json.dumps(dict(anchor_date='2026-10-30',model_records=records)))
    (workspace/'duplicate.json').write_bytes(record_path.read_bytes())
    definitions=workspace/'definitions.yaml';definitions.write_text('synthetic definitions')
    configs=tmp_path/'datasets.json'
    binding=dict(information_cutoff='2026-10-30',source_records_sha256=lifecycle.fingerprint(record_path),
                 source_files={definitions.name:lifecycle.fingerprint(definitions)},
                 post_fit_prediction_dataset_configs=datasets)
    configs.write_text(json.dumps(binding))
    return SimpleNamespace(root=root,workspace=workspace,records=record_path,configs=configs,
                           definitions=definitions,binding=binding)


def perform(source,**kwargs):
    return lifecycle.import_assets(source.workspace,'CONTESTANT_H','2026-10-30',
        records_file=source.records,datasets_file=source.configs,**kwargs)


def test_explicit_source_avoids_duplicate_discovery_and_preserves_immutable_assets(import_source):
    source=import_source
    with pytest.raises(ValueError,match='unique training record'):
        lifecycle.import_assets(source.workspace,'CONTESTANT_H','2026-10-30')
    path=perform(source,dry_run=True)
    assert not source.root.exists()
    assert perform(source)==path and path.is_file()
    first=(source.root/'artifacts/models/contestant_h/20261030/member_1.pkl').read_bytes()
    assert first==(source.workspace/'member_1/model.pkl').read_bytes()
    perform(source)
    assert (source.root/'artifacts/models/contestant_h/20261030/member_1.pkl').read_bytes()==first


@pytest.mark.parametrize('change',['records','source_config','member_coverage'])
def test_changed_or_incomplete_bound_inputs_are_rejected_before_writing(import_source,change):
    source=import_source
    if change=='records':source.records.write_text(source.records.read_text()+'\n')
    elif change=='source_config':source.definitions.write_text('changed definitions')
    else:
        source.binding['post_fit_prediction_dataset_configs'].pop('recipe_2')
        source.configs.write_text(json.dumps(source.binding))
    with pytest.raises(ValueError):perform(source)
    assert not source.root.exists()


def test_later_destination_conflict_does_not_partially_import_earlier_member(import_source):
    source=import_source
    conflict=source.root/'artifacts/configs/contestant_h/20261030/member_2.yaml'
    conflict.parent.mkdir(parents=True);conflict.write_text('different immutable definition')
    with pytest.raises(ValueError,match='immutable dataset'):perform(source)
    assert not (source.root/'artifacts/models').exists()


def test_weight_symlink_cannot_escape_selected_workspace(import_source,tmp_path):
    source=import_source
    other=tmp_path/'outside.pkl';other.write_bytes(pickle.dumps({'coefficient':9}))
    weight=source.workspace/'member_2/model.pkl';weight.unlink();weight.symlink_to(other)
    with pytest.raises(ValueError,match='outside'):perform(source)
    assert not source.root.exists()


def test_admission_verifies_only_new_participant(import_source,monkeypatch):
    from arena.inference import registered
    source=import_source;root=source.workspace
    (root/'entry.json').write_text(json.dumps({'target_id':'CONTESTANT_H'}))
    manifest=root/'participant.yaml';manifest.write_text('synthetic participant')
    old=SimpleNamespace(contestant_id='CONTESTANT_G',observation_start='2026-10-09')
    new=SimpleNamespace(contestant_id='CONTESTANT_H',observation_start='2026-10-30',source_file=manifest)
    scores=pd.Series([.2,.8],index=['STOCK_01','STOCK_02'])
    cache=root/'cache.pkl';cache.write_bytes(pickle.dumps({'CONTESTANT_H':{'2026-10-30':scores}}))
    registry=SimpleNamespace(list_contestants=lambda:[old,new],get_anonymous_id=lambda value:value)
    monkeypatch.setattr(lifecycle,'generation_root',lambda _:root)
    monkeypatch.setattr(lifecycle,'candidate_registry',lambda _:registry)
    monkeypatch.setattr(lifecycle,'candidate_cache',lambda *_:cache)
    calls=[]
    def infer(subject,*args):
        calls.append(subject.contestant_id)
        return {'2026-10-30':scores}
    monkeypatch.setattr(registered,'infer_registered',infer)
    registered.verify_asof('candidate','csi300','2026-10-30')
    assert calls==['CONTESTANT_H']
    report=json.loads((root/'verification/csi300_2026-10-30.json').read_text())
    assert report['complete'] and report['checks'][0]['max_score_difference']==0


def test_monthly_entry_public_context_has_anonymous_source_and_continuous_performance():
    target=SimpleNamespace(contestant_id='CONTESTANT_H',observation_start='2026-10-30',
                           arena_eligible_from='2026-10-30',train_cutoff='2026-10-30')
    spec=dict(public_retraining=True,update_cadence='monthly',state_asof='2026-10-30',
              first_trade_date='2026-11-02')
    data=lifecycle.public_entry_manifest(target,'CONTESTANT_G',spec)
    assert data['retrained_from']=='CONTESTANT_G'
    assert data['historical_role']=='Monthly retrained edition of CONTESTANT_G'
    assert data['retraining_context']['first_execution']=='2026-11-02'
    assert 'Monthly model revisions' in data['notes'] and 'do not clone' in data['notes']
    with pytest.raises(ValueError,match='anonymous source'):
        lifecycle.public_entry_manifest(target,'unmapped_source',spec)
