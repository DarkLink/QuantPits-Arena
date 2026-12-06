/**
 * QuantPits-Arena: Unified Data Adapter & Selector Layer
 * Provides index lookups, metric aggregations, and filtered queries across paths and contestants.
 */

// Shared identity colors. IDs, rather than rank, slot or selected-array position,
// determine colors across pools and charts. Light mode keeps each hue darker.
window.ArenaColors = {
  contestants: {
    CONTESTANT_A: ['#38bdf8', '#0369a1'], CONTESTANT_B: ['#10b981', '#047857'],
    CONTESTANT_C: ['#a855f7', '#7e22ce'], CONTESTANT_D: ['#ec4899', '#be185d'],
    CONTESTANT_E: ['#fb923c', '#c2410c'], CONTESTANT_F: ['#eab308', '#a16207'],
    CONTESTANT_G: ['#2dd4bf', '#0f766e'], CONTESTANT_H: ['#fb7185', '#be123c']
  },
  animals: {
    robot: ['#38bdf8', '#0369a1'], koala: ['#f43f5e', '#be123c'],
    'sloth-1': ['#86efac', '#15803d'], 'sloth-2': ['#4ade80', '#16a34a'],
    'sloth-3': ['#22c55e', '#166534'], 'sloth-4': ['#a3e635', '#4d7c0f'],
    'snail-1': ['#fde047', '#a16207'], 'snail-2': ['#fbbf24', '#b45309'],
    'snail-3': ['#fb923c', '#c2410c'], 'snail-4': ['#fdba74', '#9a3412'],
    turtle: ['#2dd4bf', '#0f766e'], 'rabbit-1': ['#f472b6', '#be185d'],
    'rabbit-2': ['#e879f9', '#a21caf'], 'eagle-5-1': ['#c4b5fd', '#6d28d9'],
    'eagle-11-2': ['#a78bfa', '#7c3aed'], 'eagle-44-6': ['#c084fc', '#9333ea'],
    'eagle-66-9': ['#d8b4fe', '#7e22ce'], 'eagle-88-12': ['#f0abfc', '#86198f'],
    'whale-shark': ['#818cf8', '#4338ca'],
    'meerkat-10': ['#67e8f9', '#155e75'], 'meerkat-20': ['#22d3ee', '#0e7490'],
    'meerkat-30': ['#06b6d4', '#0891b2'], 'meerkat-40': ['#7dd3fc', '#075985'],
    'meerkat-50': ['#0ea5e9', '#0284c7'], 'meerkat-60': ['#93c5fd', '#1d4ed8'],
    'meerkat-70': ['#60a5fa', '#2563eb'], 'meerkat-80': ['#a5b4fc', '#3730a3'],
    'meerkat-90': ['#bfdbfe', '#1e40af']
  },
  isDark() {
    return typeof document === 'undefined' || document.documentElement?.getAttribute('data-theme') !== 'light';
  },
  token(name, dark, light) {
    return (typeof document !== 'undefined' && window.getComputedStyle?.(document.documentElement)
      ?.getPropertyValue(name).trim()) || (this.isDark() ? dark : light);
  },
  semantic() {
    return {
      positive: this.token('--accent-positive', '#10b981', '#047857'),
      negative: this.token('--accent-negative', '#f43f5e', '#be123c'),
      warning: this.token('--accent-warning', '#f59e0b', '#b45309'),
      info: this.token('--brand-cyan', '#38bdf8', '#0369a1'),
      purple: this.token('--brand-purple', '#a78bfa', '#7c3aed'),
      market: this.token('--benchmark-market', '#f59e0b', '#b45309'),
      taotie: this.token('--benchmark-taotie', '#c084fc', '#7e22ce'),
      ghost: this.token('--benchmark-ghost', '#22d3ee', '#0e7490'),
      monkey: this.token('--benchmark-monkey', '#94a3b8', '#64748b'),
      spread: this.token('--chart-spread', '#e879f9', '#a21caf')
    };
  },
  hash(id) {
    let value = 2166136261;
    for (const char of String(id)) value = Math.imul(value ^ char.charCodeAt(0), 16777619) >>> 0;
    return value;
  },
  identity(map, id) {
    if (Object.hasOwn(map, id)) return map[id][this.isDark() ? 0 : 1];
    // New identities do not shift any existing palette entries.
    const hue = this.hash(id) % 360, s = 68, l = this.isDark() ? 65 : 35;
    const a = s * Math.min(l / 100, 1 - l / 100) / 100;
    const channel = n => {
      const k = (n + hue / 30) % 12;
      return Math.round(255 * (l / 100 - a * Math.max(-1, Math.min(k - 3, 9 - k, 1))))
        .toString(16).padStart(2, '0');
    };
    return `#${channel(0)}${channel(8)}${channel(4)}`;
  },
  animal(id) { return this.identity(this.animals, id); },
  subject(id) {
    let key = String(id || '');
    const colors = this.semantic();
    if (/ghost/i.test(key)) return colors.ghost;
    if (/taotie/i.test(key)) return colors.taotie;
    if (/csi300|market/i.test(key) || key === window.arenaAdapter?.getMarketBenchmarkName?.()) return colors.market;
    if (!key.startsWith('CONTESTANT_')) {
      const participant = window.arenaAdapter?.getAllContestants?.()
        .find(c => c.display_name === key || c.anonymous_name === key);
      key = participant?.id || participant?.contestant_id || key;
    }
    return this.identity(this.contestants, key);
  },
  modelLine(id) {
    const known = Object.keys(this.contestants).indexOf(id);
    const patterns = ['solid', [8, 4], [2, 4], [10, 3, 2, 3], [14, 5], [6, 3, 2, 3], [12, 3, 2, 3, 2, 3], [3, 2]];
    return patterns[(known < 0 ? this.hash(id) : known) % patterns.length];
  },
  path(path, paths = []) {
    // One animal across models: color models. Otherwise color animals; dash mixed models.
    const multiAnimal = new Set(paths.map(p => p.animal_id)).size > 1;
    const multiModel = new Set(paths.map(p => p.contestant_id)).size > 1;
    return {color: multiAnimal || !multiModel ? this.animal(path.animal_id) : this.subject(path.contestant_id),
      lineStyle: {type: multiAnimal && multiModel ? this.modelLine(path.contestant_id) : 'solid'}};
  },
  describe(paths) {
    const animals = new Set(paths.map(p => p.animal_id)).size;
    const models = new Set(paths.map(p => p.contestant_id)).size;
    return animals > 1 && models > 1 ? "Colors: animals · Line patterns: participants."
      : animals === 1 && models > 1 ? "Colors: participants." : "Colors: animals.";
  },
  alpha(hex, opacity) {
    return `rgba(${[1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16)).join(', ')}, ${opacity})`;
  },
  textOn(background) {
    // ECharts continuous color scales return opaque rgb() or hex fills.
    if (typeof background !== 'string') return null;
    const rgb = background.startsWith('#')
      ? [1, 3, 5].map(i => parseInt(background.slice(i, i + 2), 16))
      : background.match(/[\d.]+/g)?.slice(0, 3).map(Number);
    if (!rgb || rgb.length !== 3 || rgb.some(v => !Number.isFinite(v))) return null;
    const luminance = rgb.map(v => v / 255)
      .map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4)
      .reduce((sum, v, i) => sum + v * [.2126, .7152, .0722][i], 0);
    return luminance > Math.sqrt(1.05 * .05) - .05 ? '#000000' : '#ffffff';
  }
};

class ArenaDataAdapter {
  constructor(rawData) {
    if (!rawData) {
      const activeSid = window.ArenaApp?.currentSeasonId || "season_01";
      if (window.ARENA_SEASONS_DATA && window.ARENA_SEASONS_DATA[activeSid]) {
        rawData = window.ARENA_SEASONS_DATA[activeSid];
      } else if (window.ARENA_DATA_PREVIEW) {
        window.ARENA_DATA = window.ARENA_DATA_PREVIEW;
        rawData = window.ARENA_DATA_PREVIEW;
      } else {
        rawData = window.ARENA_DATA;
      }
    }
    this.raw = rawData || window.ARENA_DATA || {};
    this.metadata = this.raw.metadata || this.raw.meta || {};
    this.meta = this.metadata;
    this.isPreview = !!this.metadata.preview;
    this.contestants = this.raw.contestants || [];
    this.paths = this.raw.paths || [];
    this.navTimeline = this.raw.nav_timeline || { dates: [], curves: {} };
    this.monkeyDistributions = this.raw.monkey_null_distributions || [];
    this.decisionForks = this.raw.decision_forks || [];
    this.matrix = this.raw.matrix || { rows: [], columns: [], data: {} };

    // Index lookup maps
    this.contestantMap = new Map();
    this.contestants.forEach(c => {
      // Standardize fields for view compatibility
      c.id = c.id || c.contestant_id;
      c.anonymous_name = c.anonymous_name || c.display_name || c.contestant_id;
      c.bio = c.bio || c.historical_role || "Historical quantitative model candidate.";
      c.retire_date = c.burial_date || c.retire_date || c.train_cutoff || "2026-06-26";
      c.retire_reason = c.retire_reason || c.historical_role || "Archived candidate model.";
      c.status = c.status || (c.observation_start ? "OBSERVATION" : "RETIRED");
      c.architecture_type = c.architecture_type || c.training_mode || "Multi-Factor Ensemble";
      c.lineage = c.lineage || c.family || "Family-Alpha";
      c.historical_is_sharpe = c.historical_is_sharpe !== undefined ? c.historical_is_sharpe : (c.legacy_is_sharpe ?? null);
      c.legacy_is_sharpe = c.historical_is_sharpe;
      c.historical_is_return_pct = c.historical_is_return_pct ?? null;
      c.historical_is_mdd_pct = c.historical_is_mdd_pct ?? null;
      c.historical_sys_ann_return_pct = c.historical_sys_ann_return_pct !== undefined ? c.historical_sys_ann_return_pct : null;
      c.historical_metric_basis = c.historical_metric_basis || "Cashflow-adjusted cumulative system return from weekly inception (2024-10-21) up to burial date";
      if(c.observation_start){
        c.retire_date=null;c.retire_reason=null;c.architecture_type=null;
        c.lineage='Anonymous';c.historical_metric_basis=null;
      }
      if (c.integrity_class === 'RETROSPECTIVE') {
        c.status = 'REPLAY';
        c.bio = null;
        if (c.training_mode === 'fusion' && /^\d{4}-(0[1-9]|1[0-2])$/.test(c.training_month)) {
          const date = new Date(`${c.training_month}-01T00:00:00Z`);
          const month = date.toLocaleDateString('en-US', {month: 'long', year: 'numeric', timeZone: 'UTC'});
          c.bio = `Fusion model trained in ${month}.`;
        }
        c.retire_date = c.retire_reason = c.architecture_type = c.historical_metric_basis = null;
      }

      this.contestantMap.set(c.contestant_id, c);
      this.contestantMap.set(c.id, c);
    });

    this.decisionForks.forEach(f => {
      f.id = f.id || f.fork_id;
      f.date = f.date || f.decision_date;
      f.chosen_contestant_id = f.chosen_contestant_id || f.chosen_id;
      f.rejected_contestant_id = f.rejected_contestant_id || f.rejected_id;
      f.description = f.description || f.historical_context;
      f.chosen_reason = f.chosen_reason || "Promoted based on model validation criteria across market regimes.";
      f.rejected_reason = f.rejected_reason || "Retired or demoted per selection protocol.";
    });

    this.pathMap = new Map();
    this.paths.forEach(p => {
      // Statistical data normalization: preserve full-precision empirical values and N/A
      if (p.percentile_rank !== undefined && p.percentile_rank !== null) {
        p.percentile_rank = Number(p.percentile_rank);
      }
      if (p.monkey_percentile !== undefined && p.monkey_percentile !== null) {
        p.monkey_percentile = Number(p.monkey_percentile);
      }
      if (p.empirical_p_value !== undefined && p.empirical_p_value !== null) {
        p.empirical_p_value = Number(p.empirical_p_value);
      }
      if (p.p_value !== undefined && p.p_value !== null) {
        p.p_value = Number(p.p_value);
      }
      // Badge text normalization: replace any legacy "Alpha (p < 0.05)" or "Monkey Slayer"
      if (Array.isArray(p.badges)) {
        p.badges = p.badges.map(b => {
          if (b === "Top 1% Monkey Slayer") return "Top 1% vs Null";
          if (b === "Alpha (p < 0.05)") return "p < 0.05 vs Null";
          return b;
        });
      }
      // Strategy spec fallback resolution
      if (!p.strategy_spec) {
        const animal = this.getAllAnimals().find(a => a.id === p.animal_id);
        p.strategy_spec = animal ? animal.spec : null;
      }
      if (p.mean_cash_ratio_pct === undefined && p.mean_cash_ratio !== undefined) {
        p.mean_cash_ratio_pct = Number(p.mean_cash_ratio);
      }
      if (p.max_cash_ratio_pct === undefined && p.max_cash_ratio !== undefined) {
        p.max_cash_ratio_pct = Number(p.max_cash_ratio);
      }

      this.pathMap.set(p.path_id, p);
    });

    this.monkeyMap = new Map();
    this.monkeyDistributions.forEach(m => {
      const parseVal = v => (v !== undefined && v !== null ? parseFloat(String(v).replace("%", "")) : 0);
      m.monkey_min = m.monkey_min !== undefined ? parseVal(m.monkey_min) : parseVal(m.min_return_pct);
      m.monkey_p05 = m.monkey_p05 !== undefined ? parseVal(m.monkey_p05) : parseVal(m.p05_return_pct);
      m.monkey_median = m.monkey_median !== undefined ? parseVal(m.monkey_median) : parseVal(m.median_return_pct);
      m.monkey_mean = m.monkey_mean !== undefined ? parseVal(m.monkey_mean) : parseVal(m.mean_return_pct);
      m.monkey_p95 = m.monkey_p95 !== undefined ? parseVal(m.monkey_p95) : parseVal(m.p95_return_pct);
      m.monkey_max = m.monkey_max !== undefined ? parseVal(m.monkey_max) : parseVal(m.max_return_pct);
      this.monkeyMap.set(m.strategy_spec, m);
    });
  }

  formatPValue(pVal) {
    if (pVal === undefined || pVal === null || !Number.isFinite(Number(pVal))) return "N/A";
    const num = Number(pVal);
    if (num < 0.001) return num.toExponential(3);
    return num.toPrecision(6);
  }

  formatPercentile(rank, n = 100000) {
    if (rank === undefined || rank === null || !Number.isFinite(Number(rank))) return "N/A";
    const num = Number(rank);
    const resolution = 100 / (n + 1);
    if (num <= 0) {
      return `0% (finite rank)`;
    }
    if (num >= 100 - resolution - 0.005) {
      return `${num.toFixed(n >= 100000 ? 3 : 1)}% (finite rank)`;
    }
    return `${num.toFixed(n >= 100000 ? 3 : 1)}%`;
  }

  getContestants() {
    return this.contestants;
  }

  getAllContestants() {
    const cutoff = this.metadata.cutoff || this.getNavDates().at(-1);
    return this.contestants.filter(c => !c.observation_start || c.observation_start <= cutoff);
  }

  getPairComparison(referenceId, candidateId, animalId = 'robot', start = null, end = null) {
    const result = this.getComparisonWindow([referenceId,candidateId],animalId,start,end);
    const [left,right] = result.profiles;
    return {...result,referenceId,candidateId,animalId,reference:left.curve,candidate:right.curve,
      spread:right.curve.map((value,i)=>(value-left.curve[i])*100),
      referenceReturn:left.totalReturnPct,candidateReturn:right.totalReturnPct,
      referenceMdd:left.maxDrawdownPct,candidateMdd:right.maxDrawdownPct};
  }

  getComparisonWindow(subjectIds, animalId = 'robot', start = null, end = null) {
    const ids=subjectIds.filter(Boolean);
    if(!ids.length)throw Error('Choose at least one subject.');
    const dates = this.getNavDates();
    const subjects=ids.map(id=>{
      const benchmark=id.startsWith('BENCHMARK_');
      const path=benchmark?null:this.getPath(`${id}_${animalId}`);
      if(!benchmark&&!path)throw Error(`${id} does not cover the selected animal.`);
      const profile=this.getSubjectProfile(id,animalId);
      if(!profile)throw Error('The selected subject is unavailable.');
      const curve=benchmark?profile.curve:this.getNavCurve(path.path_id);
      return {profile,curve,anchor:path?.observation_start||profile.contestant?.observation_start||dates[0]};
    });
    const earliest = [dates[0],...subjects.map(s=>s.anchor)].sort().at(-1);
    start = start || earliest;
    end = end || dates.at(-1);
    if (start < earliest) throw Error(`The common observation anchor is ${earliest}.`);
    const first = dates.indexOf(start), last = dates.indexOf(end);
    if (first < 0 || last < first) throw Error('Choose available valuation dates in ascending order.');
    const valid = values => values.length === last-first+1 && values.every(v => typeof v === 'number' && Number.isFinite(v) && v > 0);
    const profiles=subjects.map(({profile,curve})=>{
      const values=curve.slice(first,last+1);
      if(!valid(values))throw Error('The selected window contains unavailable observations.');
      const normalized=values.map(v=>v/values[0]);
      let peak=1,worst=0;
      for(const value of normalized){peak=Math.max(peak,value);worst=Math.max(worst,(1-value/peak)*100);}
      return {...profile,curve:normalized,totalReturnPct:(normalized.at(-1)-1)*100,
        maxDrawdownPct:worst,sharpeRatio:null,nullCourt:'N/A · selected window',start,end};
    });
    return {profiles,start,end,earliest,dates:dates.slice(first,last+1),sessions:last-first};
  }

  getComparisonPresets() {
    const available=new Map(this.getAllContestants().map(c=>[c.id,c]));
    const preferred=[];
    for(const candidate of available.values()){
      const visited=new Set([candidate.id]);
      let reference=candidate.retrained_from;
      while(available.has(reference)&&!visited.has(reference)){
        visited.add(reference);
        preferred.push({
          id:`compare_${reference}_${candidate.id}`,title:`${reference.replace('CONTESTANT_','')} / ${candidate.id.replace('CONTESTANT_','')}`,
          chosen_contestant_id:candidate.id,rejected_contestant_id:reference,reference_id:'',
          decision_date:candidate.observation_start,
          description:`Compare ${candidate.id} with ${reference} over their common observation window. Spread is ${candidate.id} minus ${reference}, in percentage points.`});
        reference=available.get(reference).retrained_from;
      }
    }
    return [...preferred,...this.getDecisionForks()];
  }

  getContestant(cid) {
    if (!cid) return this.contestants[0] || null;
    if (typeof cid === "object") {
      cid = cid.contestant_id || cid.id || cid.cid;
    }
    return this.contestantMap.get(cid) || this.contestants.find(c => c.id === cid || c.contestant_id === cid) || null;
  }

  getAllPaths() {
    return this.paths;
  }

  getPath(pathId) {
    return this.pathMap.get(pathId) || null;
  }

  getMonkeyDistribution(specId) {
    return this.monkeyMap.get(specId) || null;
  }

  getAnimalPaths(animalId) {
    return this.paths
      .filter(p => p.contestant_id !== "BENCHMARK" && p.animal_id === animalId)
      .sort((a, b) => b.total_return_pct - a.total_return_pct);
  }

  getAllAnimals() {
    return [
      // 1. Baseline
      {
        id: "robot",
        name: "Robot 22/3 (Baseline)",
        category: "Baseline",
        badge: "Standard Canonical",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Canonical execution container. Selects top-22 stocks by model score, rebalancing 3 positions each week. Serves as the primary reference policy."
      },
      // 2. Execution Lag (Sloth)
      {
        id: "sloth-1",
        name: "Sloth-1 (1-Week Lag)",
        category: "Execution Lag",
        badge: "Latency Stress",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Starts in cash for 1 weekly cycle, then rebalances using rankings delayed by 1 cycle. Tests signal latency with a cash-only initial period."
      },
      {
        id: "sloth-2",
        name: "Sloth-2 (2-Week Lag)",
        category: "Execution Lag",
        badge: "Latency Stress",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Starts in cash for 2 weekly cycles, then rebalances using rankings delayed by 2 cycles. Tests sensitivity to delayed information and initial market exposure."
      },
      {
        id: "sloth-3",
        name: "Sloth-3 (3-Week Lag)",
        category: "Execution Lag",
        badge: "Latency Stress",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Starts in cash for 3 weekly cycles, then rebalances using rankings delayed by 3 cycles. Tests behavior under a longer signal delay."
      },
      {
        id: "sloth-4",
        name: "Sloth-4 (4-Week Lag)",
        category: "Execution Lag",
        badge: "Latency Stress",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Starts in cash for 4 weekly cycles, then rebalances using rankings delayed by 4 cycles. Returns also reflect the initial cash-exposure gap, not signal durability alone."
      },
      // 3. Stale Holding (Snail)
      {
        id: "snail-1",
        name: "Snail-1 (1-Week Holding Delay)",
        category: "Stale Holding",
        badge: "Exit Inertia",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Enters immediately using the initial ranking, then rebalances using rankings delayed by 1 weekly cycle. Unlike Sloth, it has no initial cash-only period."
      },
      {
        id: "snail-2",
        name: "Snail-2 (2-Week Holding Delay)",
        category: "Stale Holding",
        badge: "Exit Inertia",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Enters immediately and reuses the initial ranking during the transition, then rebalances using rankings delayed by 2 weekly cycles. Tests signal delay with an invested start."
      },
      {
        id: "snail-3",
        name: "Snail-3 (3-Week Holding Delay)",
        category: "Stale Holding",
        badge: "Exit Inertia",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Enters immediately and reuses the initial ranking during the transition, then rebalances using rankings delayed by 3 weekly cycles. Tests signal delay with an invested start."
      },
      {
        id: "snail-4",
        name: "Snail-4 (4-Week Holding Delay)",
        category: "Stale Holding",
        badge: "Exit Inertia",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Enters immediately and reuses the initial ranking during the transition, then rebalances using rankings delayed by 4 weekly cycles. Orders are based on delayed rankings rather than a fixed extension of each holding."
      },
      // 4. Turnover & Friction (Turtle & Rabbit)
      {
        id: "turtle",
        name: "Turtle (Low Turnover)",
        category: "Turnover Friction",
        badge: "Friction Minimization",
        spec: "P_22_1",
        topk: 22,
        n_drop: 1,
        description: "Ultra-low rebalancing frequency. Replaces only 1 stock per week (4.5% turnover), minimizing transaction slippage and commission."
      },
      {
        id: "rabbit-1",
        name: "Rabbit-1 (50% Turnover)",
        category: "Turnover Friction",
        badge: "High Turnover",
        spec: "P_22_11",
        topk: 22,
        n_drop: 11,
        description: "High turnover handler. Rotates half the portfolio (11 stocks) weekly. Tests whether incremental ranking turnover pays for trading friction."
      },
      {
        id: "rabbit-2",
        name: "Rabbit-2 (100% Full Liquidation)",
        category: "Turnover Friction",
        badge: "Extreme Turnover",
        spec: "P_22_22",
        topk: 22,
        n_drop: 22,
        description: "Total portfolio liquidation and replacement each week. Tests pure single-period signal predictive power with maximum transaction friction."
      },
      // 5. Polarity Inversion (Koala)
      {
        id: "koala",
        name: "Koala (Inverted Polarity)",
        category: "Polarity Inversion",
        badge: "Falsification Test",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: "Selects from the bottom of the ranking as a directional sanity check. A sound ranking should maintain meaningful positive separation from its inverted selection."
      },
      // 6. Capacity & Breadth (Eagle & Whale Shark)
      {
        id: "eagle-5-1",
        name: "Eagle-5/1 (Ultra Concentrated)",
        category: "Capacity & Breadth",
        badge: "Concentration Stress",
        spec: "P_5_1",
        topk: 5,
        n_drop: 1,
        description: "Extreme concentration in top 5 stocks. High idiosyncratic risk, tests extreme top-percentile signal purity."
      },
      {
        id: "eagle-11-2",
        name: "Eagle-11/2 (Compact Portfolio)",
        category: "Capacity & Breadth",
        badge: "Compact Breadth",
        spec: "P_11_2",
        topk: 11,
        n_drop: 2,
        description: "Compact 11-stock portfolio. Half the size of Robot, balancing idiosyncratic focus with factor diversification."
      },
      {
        id: "eagle-44-6",
        name: "Eagle-44/6 (2x Capacity Breadth)",
        category: "Capacity & Breadth",
        badge: "Capacity Expansion",
        spec: "P_44_6",
        topk: 44,
        n_drop: 6,
        description: "Double capacity breadth (44 stocks). Tests whether alpha is concentrated or spans deep into the cross-section."
      },
      {
        id: "eagle-66-9",
        name: "Eagle-66/9 (3x Capacity Breadth)",
        category: "Capacity & Breadth",
        badge: "Capacity Expansion",
        spec: "P_66_9",
        topk: 66,
        n_drop: 9,
        description: "Triple capacity breadth (66 stocks). Simulates medium-large fund deployment capacity."
      },
      {
        id: "eagle-88-12",
        name: "Eagle-88/12 (4x Capacity Breadth)",
        category: "Capacity & Breadth",
        badge: "Capacity Expansion",
        spec: "P_88_12",
        topk: 88,
        n_drop: 12,
        description: "Quadruple capacity breadth (88 stocks). Tests scalability towards institutional fund size."
      },
      {
        id: "whale-shark",
        name: "Whale Shark (123-Stock Breadth)",
        category: "Capacity & Breadth",
        badge: "Large Cap Breadth",
        spec: "P_123_17",
        topk: 123,
        n_drop: 17,
        description: "Targets 123 holdings with DropN=17 across every pool. This is half of the 246-stock subset; its share of expanded pools is smaller. Actual holdings remain subject to execution constraints."
      },
      // 7. Percentile Decile Slices (Meerkat)
      ...[10, 20, 30, 40, 50, 60, 70, 80, 90].map(p => ({
        id: `meerkat-${p}`,
        name: `Meerkat-${p} (${p}% Decile Slice)`,
        category: "Percentile Deciles",
        badge: "Monotonicity Test",
        spec: "P_22_3",
        topk: 22,
        n_drop: 3,
        description: `Selects 22 stocks centered around the ${p}th percentile of model ranking. Tests for clean monotonic return decay across deciles.`
      }))
    ];
  }

  getNavDates() {
    return this.navTimeline.dates || [];
  }

  getTimelineDates() {
    return this.getNavDates();
  }

  getMarketBenchmarkName() {
    let name = this.metadata.market_benchmark_name || "CSI 300";
    name = name.replace(/\s*\(Market Benchmark\)/i, "").replace(/\(\)/g, "").trim();
    return name || "CSI 300";
  }

  getMarketBenchmarkCode() {
    return this.metadata.market_benchmark_code || "SH000300";
  }

  getMarketBenchmarkReturn() {
    const reported = this.metadata.market_benchmark_return_pct ?? this.metadata.csi300_return_pct;
    return this.getCurveReturn(this.getBenchmarkMarketCurve(), reported);
  }

  getCurveReturn(curve, reported) {
    if (Number.isFinite(reported)) return reported;
    const first = curve[0], last = curve.at(-1);
    return Number.isFinite(first) && first > 0 && Number.isFinite(last) ? (last / first - 1) * 100 : null;
  }

  getBenchmarkReturnForPath(path, benchmarkId) {
    if (!path.observation_start) {
      if (benchmarkId === 'BENCHMARK_taotie') return this.getTaotieReturn();
      if (benchmarkId === 'BENCHMARK_ghost_taotie') return this.getGhostTaotieReturn();
      return this.getMarketBenchmarkReturn();
    }
    const first = this.getNavDates().indexOf(path.observation_start);
    return first < 0 ? null : this.getCurveReturn(this.getNavCurve(benchmarkId).slice(first));
  }

  getBenchmarkMarketCurve() {
    if (this.navTimeline && this.navTimeline.curves) {
      const code = (this.metadata.universe_code || "").toLowerCase();
      if (code && this.navTimeline.curves[`BENCHMARK_${code}`]) return this.navTimeline.curves[`BENCHMARK_${code}`];
      if (this.navTimeline.curves["BENCHMARK_market"]) return this.navTimeline.curves["BENCHMARK_market"];
      for (const k of Object.keys(this.navTimeline.curves)) {
        if (k.startsWith("BENCHMARK_") && !k.toLowerCase().includes("taotie")) {
          return this.navTimeline.curves[k];
        }
      }
      if (this.navTimeline.curves["BENCHMARK_csi300"]) return this.navTimeline.curves["BENCHMARK_csi300"];
    }
    return [];
  }

  getMarketDrawdown() {
    if (this.navTimeline && this.navTimeline.drawdowns) {
      const code = (this.metadata.universe_code || "").toLowerCase();
      if (code && this.navTimeline.drawdowns[`BENCHMARK_${code}`]) return this.navTimeline.drawdowns[`BENCHMARK_${code}`];
      if (this.navTimeline.drawdowns["BENCHMARK_market"]) return this.navTimeline.drawdowns["BENCHMARK_market"];
      for (const k of Object.keys(this.navTimeline.drawdowns)) {
        if (k.startsWith("BENCHMARK_") && !k.toLowerCase().includes("taotie")) {
          return this.navTimeline.drawdowns[k];
        }
      }
      if (this.navTimeline.drawdowns["BENCHMARK_csi300"]) return this.navTimeline.drawdowns["BENCHMARK_csi300"];
    }
    return [];
  }

  getNavCurve(pathId) {
    if (!pathId) return [];
    if (pathId === "BENCHMARK_taotie" || pathId === "taotie") return this.getBenchmarkTaotieCurve();
    if (pathId === "BENCHMARK_ghost_taotie" || pathId === "ghost_taotie") return this.getBenchmarkGhostTaotieCurve();
    if (pathId.startsWith("BENCHMARK_") || pathId === "market" || pathId.toLowerCase().startsWith("csi")) {
      return this.getBenchmarkMarketCurve();
    }
    return (this.navTimeline && this.navTimeline.curves && this.navTimeline.curves[pathId]) || [];
  }

  getBenchmarkTaotieCurve() {
    return (this.navTimeline && this.navTimeline.curves && this.navTimeline.curves["BENCHMARK_taotie"]) || [];
  }

  getBenchmarkCsi300Curve() {
    return this.getBenchmarkMarketCurve();
  }

  getPathDrawdown(pathId) {
    if (!pathId) return [];
    if (pathId === "BENCHMARK_taotie" || pathId === "taotie") return this.getTaotieDrawdown();
    if (pathId === "BENCHMARK_ghost_taotie" || pathId === "ghost_taotie") return this.getGhostTaotieDrawdown();
    if (pathId.startsWith("BENCHMARK_") || pathId === "market" || pathId.toLowerCase().startsWith("csi")) {
      return this.getMarketDrawdown();
    }
    return (this.navTimeline && this.navTimeline.drawdowns && this.navTimeline.drawdowns[pathId]) || [];
  }

  getPathExcessMarket(pathId) {
    return this.getPathExcessCSI300(pathId);
  }

  getPathExcessCSI300(pathId) {
    if (this.navTimeline && this.navTimeline.excess_csi300 && this.navTimeline.excess_csi300[pathId]) {
      return this.navTimeline.excess_csi300[pathId];
    }
    return this.getPathExcessBenchmark(pathId, 'BENCHMARK_csi300');
  }

  getCsi300Drawdown() {
    return this.getMarketDrawdown();
  }

  getTaotieDrawdown() {
    return (this.navTimeline && this.navTimeline.drawdowns && this.navTimeline.drawdowns["BENCHMARK_taotie"]) || [];
  }

  getCsi300Return() {
    return this.getMarketBenchmarkReturn();
  }

  getTaotieReturn() {
    return this.getCurveReturn(this.getBenchmarkTaotieCurve(), this.metadata.taotie_return_pct);
  }

  getTaotieDisplayName() {
    const meta = this.metadata || {};
    if (meta.active_benchmarks) {
      const tb = meta.active_benchmarks.find(b => typeof b === 'string' && b.startsWith("Taotie"));
      if (tb) return tb;
    }
    const p = this.getPath("BENCHMARK_taotie");
    if (p && p.display_name && !p.display_name.includes("BENCHMARK")) return p.display_name;
    return "Taotie (Executable Passive)";
  }

  getTaotieShortName() {
    const meta = this.metadata || {};
    if (meta.active_benchmarks) {
      const tb = meta.active_benchmarks.find(b => typeof b === 'string' && b.startsWith("Taotie"));
      if (tb) {
        const m = tb.match(/\(([^)]+)\)$/);
        if (m) return `Taotie (${m[1]})`;
        return tb;
      }
    }
    return "Taotie";
  }

  hasGhostTaotie() {
    return !!this.paths.find(p => p.animal_id === "ghost_taotie") || !!this.navTimeline.curves?.["BENCHMARK_ghost_taotie"];
  }

  getGhostTaotieReturn() {
    const p = this.paths.find(p => p.animal_id === "ghost_taotie");
    return this.getCurveReturn(this.getBenchmarkGhostTaotieCurve(), p?.total_return_pct);
  }

  getBenchmarkGhostTaotieCurve() {
    return this.navTimeline.curves?.["BENCHMARK_ghost_taotie"] || [];
  }

  getPathExcessTaotie(pathId) {
    return this.getPathExcessBenchmark(pathId, 'BENCHMARK_taotie');
  }

  getPathExcessGhostTaotie(pathId) {
    return this.getPathExcessBenchmark(pathId, 'BENCHMARK_ghost_taotie');
  }

  getPathExcessBenchmark(pathId, benchmarkId) {
    const pCurve = this.getNavCurve(pathId);
    const bCurve = this.getNavCurve(benchmarkId);
    if (!pCurve.length || !bCurve.length) return [];
    const len = Math.min(pCurve.length, bCurve.length);
    const anchor = this.getPath(pathId)?.observation_start;
    const first = anchor ? this.getNavDates().indexOf(anchor) : pCurve.findIndex(Number.isFinite);
    const pBase = pCurve[first], bBase = bCurve[first];
    const validBase = first >= 0 && Number.isFinite(pBase) && pBase > 0 && Number.isFinite(bBase) && bBase > 0;
    return pCurve.slice(0, len).map((value, i) =>
      validBase && i >= first && Number.isFinite(value) && Number.isFinite(bCurve[i])
        ? Number(((value / pBase - bCurve[i] / bBase) * 100).toFixed(2)) : null);
  }

  getSpreadCurve(pathIdA, pathIdB) {
    const curveA = this.getNavCurve(pathIdA);
    const curveB = this.getNavCurve(pathIdB);
    if (!curveA.length || !curveB.length) return [];
    const len = Math.min(curveA.length, curveB.length);
    const firstIndex = (id, curve) => {
      const anchor = this.getPath(id)?.observation_start;
      return anchor ? this.getNavDates().indexOf(anchor) : curve.findIndex(Number.isFinite);
    };
    const firstA = firstIndex(pathIdA, curveA), firstB = firstIndex(pathIdB, curveB);
    const first = firstA < 0 || firstB < 0 ? -1 : Math.max(firstA, firstB);
    const baseA = curveA[first], baseB = curveB[first];
    const validBase = first >= 0 && Number.isFinite(baseA) && baseA > 0 && Number.isFinite(baseB) && baseB > 0;
    return curveA.slice(0, len).map((value, i) =>
      validBase && i >= first && Number.isFinite(value) && Number.isFinite(curveB[i])
        ? Number(((value / baseA - curveB[i] / baseB) * 100).toFixed(2)) : null);
  }

  getGhostTaotieDrawdown() {
    const curve = this.getBenchmarkGhostTaotieCurve();
    if (!curve || curve.length === 0) return [];
    let peak = curve[0] || 1.0;
    const dds = [];
    for (let i = 0; i < curve.length; i++) {
      if (curve[i] > peak) peak = curve[i];
      const dd = peak > 0 ? ((curve[i] - peak) / peak) * 100 : 0;
      dds.push(Number(dd.toFixed(2)));
    }
    return dds;
  }

  getAllContestantsAndBenchmarks() {
    const list = this.getAllContestants().map(c => ({
      id: c.id || c.contestant_id,
      name: c.display_name || c.anonymous_name || c.id,
      isBenchmark: false,
      tag: c.retrained_from ? `Retrained from ${c.retrained_from}` : c.observation_start ? 'Observation participant' : 'Model Candidate'
    }));

    list.push({
      id: "BENCHMARK_taotie",
      name: this.getTaotieDisplayName(),
      isBenchmark: true,
      tag: "Executable Benchmark"
    });

    if (this.hasGhostTaotie()) {
      list.push({
        id: "BENCHMARK_ghost_taotie",
        name: "Ghost Taotie (Capital Granularity Scenario)",
        isBenchmark: true,
        tag: "Capital Granularity Scenario"
      });
    }

    const mName = this.getMarketBenchmarkName();
    list.push({
      id: "BENCHMARK_csi300",
      name: `${mName} (Market Benchmark)`,
      isBenchmark: true,
      tag: "Market Anchor"
    });

    return list;
  }

  getSubjectProfile(subjectId, animalId = "robot") {
    if (!subjectId) return null;

    if (subjectId === "BENCHMARK_taotie" || subjectId === "taotie") {
      const curve = this.getBenchmarkTaotieCurve();
      const dd = this.getTaotieDrawdown();
      const minDd = dd && dd.length ? Math.min(...dd) : 0;
      const lastVal = curve && curve.length ? curve[curve.length - 1] : 1.0;
      return {
        id: "BENCHMARK_taotie",
        name: this.getTaotieDisplayName(),
        shortName: this.getTaotieShortName(),
        isBenchmark: true,
        tag: "Executable Benchmark",
        curve: curve,
        totalReturnPct: Number(((lastVal - 1.0) * 100).toFixed(2)),
        maxDrawdownPct: Math.abs(Number(minDd.toFixed(2))),
        sharpeRatio: null,
        nullCourt: "N/A · benchmark reference"
      };
    }

    if (subjectId === "BENCHMARK_ghost_taotie" || subjectId === "ghost_taotie") {
      const curve = this.getBenchmarkGhostTaotieCurve();
      const dd = this.getGhostTaotieDrawdown();
      const minDd = dd && dd.length ? Math.min(...dd) : 0;
      const lastVal = curve && curve.length ? curve[curve.length - 1] : 1.0;
      return {
        id: "BENCHMARK_ghost_taotie",
        name: "Ghost Taotie (Capital Granularity Scenario)",
        shortName: "Ghost Taotie",
        isBenchmark: true,
        tag: "Capital Granularity Scenario",
        curve: curve,
        totalReturnPct: Number(((lastVal - 1.0) * 100).toFixed(2)),
        maxDrawdownPct: Math.abs(Number(minDd.toFixed(2))),
        sharpeRatio: null,
        nullCourt: "N/A · scenario reference"
      };
    }

    if (subjectId === "BENCHMARK_csi300" || subjectId === "csi300" || subjectId === "BENCHMARK_market") {
      const curve = this.getBenchmarkCsi300Curve();
      const dd = this.getCsi300Drawdown();
      const minDd = dd && dd.length ? Math.min(...dd) * 100 : 0;
      const lastVal = curve && curve.length ? curve[curve.length - 1] : 1.0;
      const mName = this.getMarketBenchmarkName();
      return {
        id: "BENCHMARK_csi300",
        name: `${mName} (Market Benchmark)`,
        shortName: mName,
        isBenchmark: true,
        tag: "Market Anchor",
        curve: curve,
        totalReturnPct: Number(((lastVal - 1.0) * 100).toFixed(2)),
        maxDrawdownPct: Math.abs(Number(minDd.toFixed(2))),
        sharpeRatio: null,
        nullCourt: "N/A · market reference"
      };
    }

    const contestant = this.getContestant(subjectId);
    const path = this.getPath(`${subjectId}_${animalId}`) || this.getPath(`${subjectId}_robot`) || (this.paths.find(p => p.contestant_id === subjectId));
    const curve = path ? this.getNavCurve(path.path_id) : [];
    const ret = path ? path.total_return_pct : (curve && curve.length ? Number(((curve[curve.length - 1] - 1.0) * 100).toFixed(2)) : 0);
    const mdd = path ? path.max_drawdown_pct : 0;
    const sharpe = path ? path.sharpe_ratio : null;
    const nullCourt = path && path.null_court && path.null_court.verdict ? path.null_court.verdict : "Not evaluated";

    return {
      id: subjectId,
      name: contestant ? (contestant.display_name || contestant.anonymous_name || contestant.id) : subjectId,
      shortName: contestant ? (contestant.display_name || contestant.anonymous_name || contestant.id) : subjectId,
      isBenchmark: false,
      tag: contestant ? (contestant.role || contestant.category || "Contestant") : "Model Candidate",
      curve: curve,
      totalReturnPct: ret,
      maxDrawdownPct: mdd,
      sharpeRatio: sharpe,
      nullCourt: nullCourt,
      contestant: contestant,
      path: path
    };
  }

  getMacroPanoramaData(metricMode = "nav", filterGroup = "top5", focusModel = "all") {
    const dates = this.getNavDates();
    if (!dates || dates.length === 0) return { dates: [], seriesList: [] };

    let candidatePaths = [];
    let alphaPaths = this.paths.filter(p => p.contestant_id !== "BENCHMARK");

    if (focusModel && focusModel !== "all") {
      alphaPaths = alphaPaths.filter(p => p.contestant_id === focusModel);
    }

    if (filterGroup === "top5") {
      // A return-ranking preset keeps its declared full-season cohort in all-model mode.
      const ranked = !focusModel || focusModel === 'all' ? alphaPaths.filter(p => p.full_season_eligible !== false) : alphaPaths;
      candidatePaths = [...ranked].sort((a, b) => b.total_return_pct - a.total_return_pct).slice(0, 6);
    } else if (filterGroup === "robot") {
      candidatePaths = alphaPaths.filter(p => p.animal_id === "robot");
    } else if (filterGroup === "eagle") {
      candidatePaths = alphaPaths.filter(p => p.animal_id.startsWith("eagle"));
    } else if (filterGroup === "sloth") {
      candidatePaths = alphaPaths.filter(p => p.animal_id.startsWith("sloth"));
    } else if (filterGroup === "snail") {
      candidatePaths = alphaPaths.filter(p => p.animal_id.startsWith("snail"));
    } else if (filterGroup === "turnover") {
      candidatePaths = alphaPaths.filter(p => p.animal_id.startsWith("rabbit") || p.animal_id === "turtle");
    } else if (filterGroup === "koala") {
      candidatePaths = alphaPaths.filter(p => p.animal_id === "koala");
    } else {
      candidatePaths = alphaPaths.slice(0, 6);
    }

    // Only a single participant's focused view uses its entry window.
    // Mixed-participant overviews retain all published histories, including null prefixes.
    const observationStart = focusModel && focusModel !== 'all'
      ? candidatePaths.map(p => p.observation_start).filter(Boolean).sort().at(-1) : null;
    if (observationStart) {
      const references = ['BENCHMARK_taotie', 'BENCHMARK_csi300'];
      if (this.hasGhostTaotie()) references.push('BENCHMARK_ghost_taotie');
      const comparison = this.getComparisonWindow(references, 'robot', observationStart);
      const curves = Object.fromEntries(comparison.profiles.map(p => [p.id, p.curve]));
      const excessId = {excess_taotie:'BENCHMARK_taotie', excess_ghost:'BENCHMARK_ghost_taotie', excess_csi300:'BENCHMARK_csi300'}[metricMode];
      const transform = curve => {
        if (metricMode === 'drawdown') {
          let peak = 1;
          return curve.map(value => {peak = Math.max(peak, value); return (value / peak - 1) * 100;});
        }
        if (excessId) return curve.map((value, i) => (value - curves[excessId][i]) * 100);
        return curve;
      };
      const seriesList = candidatePaths.map((path, i) => {
        const profile = this.getComparisonWindow([path.contestant_id], path.animal_id, observationStart).profiles[0];
        return {id:path.path_id, name:path.path_id, type:'candidate', ...window.ArenaColors.path(path, candidatePaths), path,
          data:transform(profile.curve)};
      });
      const benchmarks = [
        {id:'BENCHMARK_ghost_taotie', name:'Ghost Taotie (Capital Granularity Scenario)', type:'benchmark_ghost', color:window.ArenaColors.semantic().ghost},
        {id:'BENCHMARK_taotie', name:this.getTaotieShortName(), type:'benchmark_taotie', color:window.ArenaColors.semantic().taotie},
        {id:'BENCHMARK_csi300', name:this.getMarketBenchmarkName(), type:'benchmark_csi300', color:window.ArenaColors.semantic().market}
      ].filter(item => curves[item.id]);
      if (excessId) {
        const reference = benchmarks.find(item => item.id === excessId);
        if (reference) seriesList.push({...reference, id:`BENCHMARK_zero_${excessId.slice(10)}`,
          type:'benchmark_zero', data:comparison.dates.map(() => 0)});
      } else {
        for (const reference of benchmarks) seriesList.push({...reference, data:transform(curves[reference.id])});
      }
      return {dates:comparison.dates, seriesList, metricMode, filterGroup};
    }

    const taotieCurve = this.getBenchmarkTaotieCurve();
    const ghostTaotieCurve = this.getBenchmarkGhostTaotieCurve();
    const csi300Curve = this.getBenchmarkCsi300Curve();

    const taotieDD = this.getTaotieDrawdown();
    const ghostDD = this.getGhostTaotieDrawdown();
    const csiDD = this.getCsi300Drawdown();

    const hasGhost = this.hasGhostTaotie();
    const seriesList = [];

    candidatePaths.forEach((p, idx) => {
      let data = [];
      if (metricMode === "nav") {
        data = this.getNavCurve(p.path_id);
      } else if (metricMode === "excess_taotie") {
        data = this.getPathExcessTaotie(p.path_id);
      } else if (metricMode === "excess_ghost") {
        data = this.getPathExcessGhostTaotie(p.path_id);
      } else if (metricMode === "excess_csi300") {
        data = this.getPathExcessCSI300(p.path_id);
      } else if (metricMode === "drawdown") {
        data = this.getPathDrawdown(p.path_id);
      }

      seriesList.push({
        id: p.path_id,
        name: p.path_id,
        type: "candidate",
        ...window.ArenaColors.path(p, candidatePaths),
        data: data || [],
        path: p
      });
    });

    if (metricMode === "nav") {
      if (hasGhost && ghostTaotieCurve.length > 0) {
        seriesList.push({
          id: "BENCHMARK_ghost_taotie",
          name: "Ghost Taotie (Capital Granularity Scenario)",
          type: "benchmark_ghost",
          color: window.ArenaColors.semantic().ghost,
          lineStyle: { type: [8, 4], width: 2.2 },
          data: ghostTaotieCurve
        });
      }

      if (taotieCurve.length > 0) {
        seriesList.push({
          id: "BENCHMARK_taotie",
          name: this.getTaotieShortName(),
          type: "benchmark_taotie",
          color: window.ArenaColors.semantic().taotie,
          lineStyle: { type: [4, 4], width: 2.2 },
          data: taotieCurve
        });
      }

      if (csi300Curve.length > 0) {
        seriesList.push({
          id: "BENCHMARK_csi300",
          name: this.getMarketBenchmarkName(),
          type: "benchmark_csi300",
          color: window.ArenaColors.semantic().market,
          lineStyle: { type: [6, 6], width: 2.0 },
          data: csi300Curve
        });
      }
    } else if (metricMode === "drawdown") {
      if (hasGhost && ghostDD.length > 0) {
        seriesList.push({
          id: "BENCHMARK_ghost_taotie",
          name: "Ghost Taotie (Capital Granularity Scenario)",
          type: "benchmark_ghost",
          color: window.ArenaColors.semantic().ghost,
          lineStyle: { type: [8, 4], width: 2.2 },
          data: ghostDD
        });
      }

      if (taotieDD.length > 0) {
        seriesList.push({
          id: "BENCHMARK_taotie",
          name: this.getTaotieShortName(),
          type: "benchmark_taotie",
          color: window.ArenaColors.semantic().taotie,
          lineStyle: { type: [4, 4], width: 2.2 },
          data: taotieDD
        });
      }

      if (csiDD.length > 0) {
        seriesList.push({
          id: "BENCHMARK_csi300",
          name: this.getMarketBenchmarkName(),
          type: "benchmark_csi300",
          color: window.ArenaColors.semantic().market,
          lineStyle: { type: [6, 6], width: 2.0 },
          data: csiDD
        });
      }
    } else if (metricMode === "excess_taotie") {
      const zeroBase = dates.map(() => 0.0);
      seriesList.push({
        id: "BENCHMARK_zero_taotie",
        name: this.getTaotieShortName(),
        type: "benchmark_zero",
        color: window.ArenaColors.semantic().taotie,
        lineStyle: { type: [4, 4], width: 2.2 },
        data: zeroBase
      });
    } else if (metricMode === "excess_ghost") {
      const zeroBase = dates.map(() => 0.0);
      seriesList.push({
        id: "BENCHMARK_zero_ghost",
        name: "Ghost Taotie (Capital Granularity Scenario)",
        type: "benchmark_zero",
        color: window.ArenaColors.semantic().ghost,
        lineStyle: { type: [8, 4], width: 2.2 },
        data: zeroBase
      });
    } else if (metricMode === "excess_csi300") {
      const zeroBase = dates.map(() => 0.0);
      seriesList.push({
        id: "BENCHMARK_zero_csi300",
        name: this.getMarketBenchmarkName(),
        type: "benchmark_zero",
        color: window.ArenaColors.semantic().market,
        lineStyle: { type: [6, 6], width: 2.0 },
        data: zeroBase
      });
    }

    return {
      dates: dates,
      seriesList: seriesList,
      metricMode: metricMode,
      filterGroup: filterGroup
    };
  }

  getCurrentSeasonMeta() {
    let sid = this.metadata.season_id || window.ArenaApp?.currentSeasonId || "season_01";
    if (sid === "season_1") sid = "season_01";
    const seasons = window.ARENA_SEASONS_INDEX || [];
    const fromIndex = seasons.find(s => s.id === sid) || {};
    return { ...this.metadata, ...fromIndex, id: sid };
  }

  getDispatchesData() {
    return this.raw.dispatches || null;
  }

  getDecisionForks() {
    return this.decisionForks;
  }

  getDecisionFork(forkId) {
    return this.decisionForks.find(f => f.fork_id === forkId || f.id === forkId) || null;
  }

  /**
   * Global KPI summary metrics
   */
  getGlobalKPIs() {
    const admitted = new Set(this.getAllContestants().map(c => c.id));
    const participantPaths = this.paths.filter(p => admitted.has(p.contestant_id));
    const alphaPaths = participantPaths.filter(p => p.full_season_eligible !== false);
    const observationPaths = participantPaths.filter(p => p.full_season_eligible === false);
    const rets = alphaPaths.map(p => p.total_return_pct).filter(Number.isFinite);
    const sortedRets = [...rets].sort((a, b) => a - b);
    const medianRet = sortedRets.length ? sortedRets[Math.floor(sortedRets.length / 2)] : null;
    const topRet = rets.length ? Math.max(...rets) : null;
    const sharpes = alphaPaths.map(p => p.sharpe_ratio).filter(Number.isFinite);
    const bestSharpe = sharpes.length ? Math.max(...sharpes) : null;

    const tested = alphaPaths.filter(p => Number.isFinite(p.empirical_p_value));
    const sigCount = tested.filter(p => p.empirical_p_value < 0.05).length;
    const sigPct = tested.length ? ((sigCount / tested.length) * 100).toFixed(1) + '%' : 'N/A';

    const taotieRet = this.getTaotieReturn();
    const csi300Ret = this.getCsi300Return();

    return {
      totalPaths: participantPaths.length,
      contestantCount: new Set(participantPaths.map(p => p.contestant_id)).size,
      fullSeasonPaths: alphaPaths.length,
      observationPaths: observationPaths.length,
      referencePaths: this.paths.filter(p => p.contestant_id === 'BENCHMARK').length,
      testedPaths: tested.length,
      testFamilySize: tested.find(p => p.family_size > 0)?.family_size ?? null,
      statSignificantCount: sigCount,
      statSignificantPct: sigPct,
      topReturn: topRet,
      medianReturn: medianRet,
      bestSharpe: bestSharpe,
      taotieReturn: taotieRet,
      csi300Return: csi300Ret
    };
  }

  getAnimalCategories() {
    const cats = new Set();
    this.paths.forEach(p => {
      if (p.animal_category) cats.add(p.animal_category);
    });
    return Array.from(cats);
  }

  getFilteredPaths(filters = {}) {
    let result = this.paths.filter(p => p.contestant_id !== "BENCHMARK");

    const cid = filters.contestantId || filters.contestant;
    if (cid && cid !== "ALL") {
      result = result.filter(p => p.contestant_id === cid);
    }

    const cat = filters.animalCategory || filters.category;
    if (cat && cat !== "ALL") {
      result = result.filter(p => p.animal_category === cat);
    }

    const q = (filters.search || filters.searchQuery || "").toLowerCase().trim();
    if (q) {
      result = result.filter(p =>
        (p.path_id && p.path_id.toLowerCase().includes(q)) ||
        (p.animal_id && p.animal_id.toLowerCase().includes(q)) ||
        (p.animal_name && p.animal_name.toLowerCase().includes(q)) ||
        (p.contestant_id && p.contestant_id.toLowerCase().includes(q))
      );
    }

    const sig = filters.significance || filters.statFilter;
    if (sig) {
      if (sig === "SIG" || sig === "SIG_95") {
        result = result.filter(p => p.empirical_p_value != null && p.empirical_p_value < 0.05);
      } else if (sig === "NOT_SIG") {
        result = result.filter(p => p.empirical_p_value != null && p.empirical_p_value >= 0.05);
      } else if (sig === "SIG_99") {
        result = result.filter(p => p.empirical_p_value != null && p.empirical_p_value < 0.01);
      }
    }

    const retFilter = filters.returnFilter;
    if (retFilter === "POSITIVE") {
      result = result.filter(p => p.total_return_pct > 0);
    } else if (retFilter === "NEGATIVE") {
      result = result.filter(p => p.total_return_pct < 0);
    }

    return result;
  }

  /**
   * Filter paths by multiple criteria (Alias)
   */
  filterPaths(filters = {}) {
    return this.getFilteredPaths(filters);
  }

  /**
   * Extract behavioral fingerprints for contestant profile
   */
  getContestantFingerprints(cid) {
    const cPaths = this.paths.filter(p => p.contestant_id === cid);
    const pathByAnimal = new Map();
    cPaths.forEach(p => pathByAnimal.set(p.animal_id, p));
    const pathReturn = animal => {
      const value = pathByAnimal.get(animal)?.total_return_pct;
      return Number.isFinite(value) ? value : null;
    };

    // 1. Delay Sensitivity (Robot, Sloth-1~4, Snail-1~4)
    const delayData = {
      lags: [0, 1, 2, 3, 4],
      sloth: [
        pathReturn("robot"),
        pathReturn("sloth-1"),
        pathReturn("sloth-2"),
        pathReturn("sloth-3"),
        pathReturn("sloth-4"),
      ],
      snail: [
        pathReturn("robot"),
        pathReturn("snail-1"),
        pathReturn("snail-2"),
        pathReturn("snail-3"),
        pathReturn("snail-4"),
      ]
    };

    // 2. Turnover Sensitivity (Turtle, Robot, Rabbit-1, Rabbit-2)
    const turnoverData = [
      { animal_id: "turtle", name: "Turtle (Low Turnover)", return: pathReturn("turtle") },
      { animal_id: "robot", name: "Robot (Standard)", return: pathReturn("robot") },
      { animal_id: "rabbit-1", name: "Rabbit-1 (50% Turnover)", return: pathReturn("rabbit-1") },
      { animal_id: "rabbit-2", name: "Rabbit-2 (100% Turnover)", return: pathReturn("rabbit-2") },
    ];

    // 3. Concentration & Capacity Breadth (Eagle 5, 11, 44, 66, 88, WhaleShark, Taotie)
    const breadthData = [
      { topk: 5, animal_id: "eagle-5-1", label: "Eagle-5/1", return: pathReturn("eagle-5-1") },
      { topk: 11, animal_id: "eagle-11-2", label: "Eagle-11/2", return: pathReturn("eagle-11-2") },
      { topk: 22, animal_id: "robot", label: "Robot-22/3", return: pathReturn("robot") },
      { topk: 44, animal_id: "eagle-44-6", label: "Eagle-44/6", return: pathReturn("eagle-44-6") },
      { topk: 66, animal_id: "eagle-66-9", label: "Eagle-66/9", return: pathReturn("eagle-66-9") },
      { topk: 88, animal_id: "eagle-88-12", label: "Eagle-88/12", return: pathReturn("eagle-88-12") },
      { topk: 123, animal_id: "whale-shark", label: "WhaleShark", return: pathReturn("whale-shark") },
      { topk: this.metadata.universe_size || null, subject_id: "BENCHMARK_taotie", label: "Taotie (Full Pool)", return: this.getContestant(cid)?.observation_start
        ? this.getBenchmarkReturnForPath(this.getContestant(cid), 'BENCHMARK_taotie')
        : this.getPath("BENCHMARK_taotie")?.total_return_pct ?? null },
    ];

    // 4. Direction Sanity (Robot vs Koala)
    const robotReturn = pathReturn("robot"), koalaReturn = pathReturn("koala");
    const directionData = {
      robot: robotReturn,
      koala: koalaReturn,
      spread: robotReturn !== null && koalaReturn !== null ? robotReturn - koalaReturn : null
    };

    // 5. Meerkat Percentile Slices (10% ~ 90%)
    const meerkatData = [];
    for (let p = 10; p <= 90; p += 10) {
      meerkatData.push({
        animal_id: `meerkat-${p}`,
        percentile: `${p}%`,
        return: pathReturn(`meerkat-${p}`)
      });
    }

    return {
      delayData,
      turnoverData,
      breadthData,
      directionData,
      meerkatData
    };
  }

  isPreviewMode() {
    return this.isPreview;
  }

  getPeriodLabel() {
    const season = this.getCurrentSeasonMeta();
    const dates = this.navTimeline?.dates || [];
    return this.metadata.period_label || `${season.anchor_date || dates[0] || ''} ~ ${season.end_date || dates[dates.length - 1] || ''} (${this.getNAVObservations()} NAV observations including anchor)`;
  }

  getNAVObservations() {
    return this.metadata.nav_observations ?? (this.navTimeline?.dates?.length || this.metadata.trading_days || 0);
  }

  getTradingDays() {
    return this.metadata.valuation_sessions ?? Math.max(0, this.getNAVObservations() - 1);
  }

  getEmbargoDate() {
    return this.metadata.preview_embargo_until || "2026-09-11";
  }
}

// Global statistical formatting helpers
// Rebased NAV ratios can differ by a few floating-point rounding steps.
window.returnSpread = function(leftPct, rightPct) {
  const difference=leftPct-rightPct;
  const scale=Math.max(1,Math.abs(1+leftPct/100),Math.abs(1+rightPct/100));
  return Math.abs(difference)<=400*Number.EPSILON*scale ? 0 : difference;
};

window.formatNumber = function(value, digits = 2, suffix = '') {
  return Number.isFinite(value) ? value.toFixed(digits) + suffix : 'N/A';
};

window.escapeHtml = function(value) {
  return String(value ?? '').replace(/[&<>"']/g, character => ({
    '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'
  })[character]);
};

window.formatPValue = function(pVal) {
  if (pVal === undefined || pVal === null || !Number.isFinite(Number(pVal))) return "N/A";
  const num = Number(pVal);
  if (num < 0.001) return num.toExponential(3);
  return num.toPrecision(6);
};

window.formatPercentile = function(rank, n = 100000) {
  if (rank === undefined || rank === null || !Number.isFinite(Number(rank))) return "N/A";
  const num = Number(rank);
  const resolution = 100 / (n + 1);
  if (num <= 0) {
    return `0% (finite rank)`;
  }
  if (num >= 100 - resolution - 0.005) {
    return `${num.toFixed(n >= 100000 ? 3 : 1)}% (finite rank)`;
  }
  return `${num.toFixed(n >= 100000 ? 3 : 1)}%`;
};

// Attach class and singleton adapter to global window scope
window.ArenaDataAdapter = ArenaDataAdapter;
window.arenaAdapter = new ArenaDataAdapter();
