import pandas as pd
import pytest

from arena.reports.refresh_release import observation_windows


def test_dispatch_reports_two_distinct_common_windows_and_the_declared_parent():
    dates=['2026-10-08','2026-10-09','2026-10-16','2026-10-23','2026-10-30']
    nav=pd.DataFrame({'CONTESTANT_A_robot':[1,1.1,1.2,1.3,1.4],
                      'CONTESTANT_G_robot':[None,1,1.1,1.2,1.25],
                      'CONTESTANT_H_robot':[None,None,1,1.05,1.1]},index=dates)
    contexts={'CONTESTANT_G':{'retrained_from':'CONTESTANT_A'},
              'CONTESTANT_H':{'retrained_from':'CONTESTANT_G'}}
    rows=observation_windows(nav,{'CONTESTANT_A_robot'},dates[-2],dates[-1],contexts)
    assert len(rows)==4
    g=[r for r in rows if r['path']=='CONTESTANT_G_robot']
    assert [r['anchor'] for r in g]==[dates[-2],dates[1]]
    assert [r['return_sessions'] for r in g]==[1,3]
    assert g[0]['difference_pp']==pytest.approx((1.25/1.2-1.4/1.3)*100)
    assert g[1]['difference_pp']==pytest.approx((1.25-1.4/1.1)*100)
    h=[r for r in rows if r['path']=='CONTESTANT_H_robot']
    assert all(r['reference_path']=='CONTESTANT_G_robot' for r in h)
    assert h[1]['anchor']==dates[2]
    assert h[1]['reference_return_pct']==pytest.approx((1.25/1.1-1)*100)


def test_identical_entry_and_reporting_windows_are_not_duplicated():
    nav=pd.DataFrame({'CONTESTANT_A_robot':[1,1.05],
                      'CONTESTANT_G_robot':[1,1.04]},index=['2026-10-09','2026-10-16'])
    rows=observation_windows(nav,{'CONTESTANT_A_robot'},'2026-10-09','2026-10-16',{})
    assert len(rows)==1
    assert rows[0]['reference_path']=='CONTESTANT_A_robot'


def test_first_admission_report_uses_staged_parent_before_publication(tmp_path,monkeypatch):
    import yaml
    from arena.reports import refresh_release
    live=tmp_path/'live';public=live/'manifests/public';public.mkdir(parents=True)
    (public/'participant.yaml').write_text(yaml.safe_dump(dict(
        contestant_id='CONTESTANT_H',retrained_from='CONTESTANT_A')))
    candidate=tmp_path/'candidate';staged=candidate/'staging/manifests/public';staged.mkdir(parents=True)
    (staged/'participant.yaml').write_text(yaml.safe_dump(dict(
        contestant_id='CONTESTANT_H',retrained_from='CONTESTANT_G')))
    monkeypatch.setattr(refresh_release,'REPO_ROOT',live)
    contexts=refresh_release.public_participant_contexts(candidate)
    nav=pd.DataFrame({'CONTESTANT_A_robot':[1,1.1],
        'CONTESTANT_G_robot':[1,1.2],'CONTESTANT_H_robot':[1,1.15]},
        index=['2026-10-30','2026-11-06'])
    rows=observation_windows(nav,{'CONTESTANT_A_robot'},'2026-10-30','2026-11-06',contexts)
    h=next(row for row in rows if row['path']=='CONTESTANT_H_robot')
    assert h['reference_path']=='CONTESTANT_G_robot'
    assert h['difference_pp']==pytest.approx(-5)
