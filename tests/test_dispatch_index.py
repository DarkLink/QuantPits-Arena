"""Localized report indexes must link to actual files, including dated slugs."""
import re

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
