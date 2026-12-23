"""Localized report indexes must link to actual files, including dated slugs."""
import re
from types import SimpleNamespace

from arena.reports import refresh_release
from arena.reports.refresh_release import write_dispatch_index


def test_localized_dispatch_index_uses_real_filenames(tmp_path):
    en=tmp_path/'en';zh=tmp_path/'zh'
    en.mkdir();zh.mkdir()
    for directory,filename in (
        (en,'episode_16_weekly_review.md'),
        (zh,'episode_16_20261023_weekly_review.md'),
    ):
        (directory/filename).write_text('# Episode 16\n\nLatest review.\n')
        (directory/'episode_15_weekly_review.md').write_text('# Episode 15\n')
        (directory/'season_csi300_20261023.md').write_text('# CSI 300 review\n')
        (directory/'season_csi300_m3.md').write_text('# September review\n')
        (directory/'season_csi500_m3_20260930.md').write_text('# Localized September review\n')
        (directory/'episodes_01_08_20260828_baseline.md').write_text('# Historical baseline\n')
        (directory/'season_csi1000_20261023.md').write_text('# CSI 1000 review\n')
        (directory/'WRITING_RULES.md').write_text('# Writing rules\n')
        write_dispatch_index(directory,'2026-10-23',language='zh' if directory==zh else 'en')
        text=(directory/'README.md').read_text()
        links=re.findall(r'\]\(([^)]+)\)',text)
        assert set(links)=={filename,'episode_15_weekly_review.md','season_csi300_20261023.md','season_csi300_m3.md',
                            'season_csi500_m3_20260930.md','episodes_01_08_20260828_baseline.md','season_csi1000_20261023.md'}
        assert all((directory/link).is_file() for link in links)
        assert text.index(f']({filename})')<text.index('](episode_15_weekly_review.md)')
        assert '2026-10-23' in text
        assert '100,000' in text
        monthly='月度与历史基线' if directory==zh else 'Monthly reports and historical baseline'
        assert text.index('](season_csi300_20261023.md)')<text.index('](season_csi1000_20261023.md)')<text.index(monthly)
        assert text.index('](season_csi500_m3_20260930.md)')>text.index(monthly)
        assert text.index('](episodes_01_08_20260828_baseline.md)')>text.index(monthly)
        before=text
        write_dispatch_index(directory,'2026-10-23',language='zh' if directory==zh else 'en')
        assert (directory/'README.md').read_text()==before


def test_generating_later_pools_preserves_current_chinese_dispatches(tmp_path, monkeypatch):
    prior, cutoff = '2026-11-27', '2026-12-04'
    datasets = {}
    for pool in ('season_csi300', 'season_csi500'):
        episodes = [dict(id=day, date=day, file=f'chronicles/en/{pool}_{day.replace("-", "")}.md')
                    for day in (prior, cutoff)]
        for entry in episodes:
            source = tmp_path/'legacy'/entry['file']
            source.parent.mkdir(parents=True, exist_ok=True)
            source.write_text('# Archived review\n')
            zh = tmp_path/'legacy/chronicles/zh'/source.name
            zh.parent.mkdir(parents=True, exist_ok=True)
            zh.write_text('# Archived Chinese review\n')
        cfg = SimpleNamespace(title=pool, description=pool, anchor_date=prior,
                              raw_dict={'dispatches': {'episodes': episodes}})
        runner = SimpleNamespace(registry=SimpleNamespace(list_contestants=lambda: ['CONTESTANT_A']))
        datasets[pool] = dict(cfg=cfg, runner=runner, dates=[prior, cutoff], nav=[1, 1])

    summary = dict(period_leader='CONTESTANT_A_robot', period_return_pct=0., leader='CONTESTANT_A_robot',
                   nav=1., return_pct=0., sessions=1, positive=0, raw=0, bonferroni=0, tested_paths=1, family_size=2)

    def dispatch(_data, _start, _end, title, language='en', **_kwargs):
        return f'# {title}\n\nCurrent {language} review.\n', summary

    monkeypatch.setattr(refresh_release, 'REPO_ROOT', tmp_path)
    monkeypatch.setattr(refresh_release.SeasonManager, 'list_seasons', lambda: list(datasets))
    monkeypatch.setattr(refresh_release, 'dispatch', dispatch)
    refresh_release.build_dispatches(tmp_path, datasets)

    source = tmp_path/'staging/chronicles/en/README.md'
    mirror = tmp_path/'staging/web/chronicles/en/README.md'
    assert mirror.read_bytes() == source.read_bytes()
    for pool in datasets:
        published = tmp_path/'staging/chronicles/zh'
        assert 'Current zh review.' in (published/f'{pool}_20261204.md').read_text()
        assert (published/f'{pool}_20261127.md').read_text() == '# Archived Chinese review\n'
