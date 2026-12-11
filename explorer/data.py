from pathlib import Path
import numpy as np
import pandas as pd

REQUIRED = ['station','latitude','longitude','time','reference','satellite']
OPTIONAL = ['product','surface','reference_aod550','valid_pixel_fraction','n_pixels','n_pixels_available','n_reference','meets_requirement','chi2','nv_ref','nv_dolp','country','city']

def discover(directory):
    """Discover internally supplied matchup CSV files, including named experiments."""
    return sorted(p for p in Path(directory).glob("*.csv") if p.is_file())

def compact(source, destination):
    df = pd.read_csv(source)
    missing = set(REQUIRED)-set(df)
    if missing: raise ValueError(f'Missing columns: {missing}')
    df[REQUIRED+[c for c in OPTIONAL if c in df]].to_csv(destination,index=False)

def load(path):
    d = pd.read_csv(path)
    missing = set(REQUIRED)-set(d)
    if missing: raise ValueError(f'Missing columns: {missing}')
    d = d.copy()
    d['uid'] = np.arange(len(d)).astype(str)
    d['time'] = pd.to_datetime(d.time,utc=True,errors='coerce',format='mixed')
    for c in ['latitude','longitude','reference','satellite','reference_aod550','valid_pixel_fraction','n_pixels','n_pixels_available','n_reference','chi2','nv_ref','nv_dolp']:
        if c in d: d[c] = pd.to_numeric(d[c],errors='coerce').replace([np.inf,-np.inf],np.nan)
    d = d.dropna(subset=REQUIRED)
    d = d[d.latitude.between(-90,90)&d.longitude.between(-180,180)].copy()
    if 'surface' not in d: d['surface']='unknown'
    d['surface']=d.surface.fillna('unknown').astype(str).str.lower()
    if 'valid_pixel_fraction' in d: d['coverage']=100*d.valid_pixel_fraction
    elif {'n_pixels','n_pixels_available'}<=set(d): d['coverage']=100*d.n_pixels/d.n_pixels_available.where(d.n_pixels_available>0)
    else: d['coverage']=np.nan
    d['coverage']=d.coverage.where(d.coverage.between(0,100))
    d['error']=d.satellite-d.reference
    return d

def screen(d, surfaces, dates, coverage=0, rules=None):
    start,end=(pd.Timestamp(x,tz='UTC') for x in dates)
    mask=d.surface.isin(surfaces)&(d.time>=start)&(d.time<end+pd.Timedelta(days=1))
    if coverage>0: mask &= d.coverage.ge(coverage)
    for key,lo,hi in rules or []:
        if lo is not None: mask &= d[key].ge(lo)
        if hi is not None: mask &= d[key].le(hi)
    return d.loc[mask].copy()
