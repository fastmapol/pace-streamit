import numpy as np
import plotly.graph_objects as go

BLUE='#2475ac'; ORANGE='#df852b'; PINK='#c218a8'

def map_fig(g, metric, focus='', selected=(), limits=None):
    lo,hi=limits or (0,1)
    fig=go.Figure(go.Scattergeo(lat=g.latitude,lon=g.longitude,mode='markers',customdata=g[['station','n']].to_numpy(),text=g.station,marker=dict(size=8,color=g[metric],colorscale='RdBu_r' if metric=='bias' else 'Viridis',cmin=lo,cmax=hi,showscale=True,colorbar=dict(title=metric,thickness=12)),hovertemplate='%{text}<br>N=%{customdata[1]}<br>Value=%{marker.color:.3f}<extra></extra>'))
    for names,color,label in [(selected,ORANGE,'Selected'),([focus] if focus else [],PINK,'Focused')]:
        h=g[g.station.isin(names)]
        if len(h): fig.add_trace(go.Scattergeo(lat=h.latitude,lon=h.longitude,mode='markers',customdata=h[['station','n']].to_numpy(),text=h.station,marker=dict(size=13,color=color,symbol='circle-open',line=dict(width=2)),name=label,hovertemplate='%{text}<extra></extra>'))
    fig.update_geos(projection_type='natural earth',showland=True,landcolor='#e9ecef',showocean=True,oceancolor='#f6faff',showcountries=True,countrycolor='#c8cdd2')
    fig.update_layout(height=320,margin=dict(l=0,r=0,t=35,b=0),title=metric.capitalize(),showlegend=False,dragmode='select')
    return fig

def scatter(d,focus='',selected=(),log=False):
    fig=go.Figure(); q=d[(d.reference>0)&(d.satellite>0)] if log else d
    chosen=q.uid.isin(selected); focused=q.station.eq(focus)
    for mask,label,color,size in [(~chosen&~focused,'All matchups',BLUE,5),(chosen,'Selected',ORANGE,7),(focused,'Focused station',PINK,8)]:
        h=q[mask]; fig.add_trace(go.Scattergl(x=h.reference,y=h.satellite,mode='markers',name=label,customdata=h[['uid','station']].to_numpy(),marker=dict(color=color,size=size,opacity=.65),hovertemplate='%{customdata[1]}<br>AERONET %{x:.4f}<br>Retrieval %{y:.4f}<extra></extra>'))
    if len(q):
        lo=min(q.reference.min(),q.satellite.min()); hi=max(q.reference.max(),q.satellite.max()); fig.add_trace(go.Scatter(x=[lo,hi],y=[lo,hi],mode='lines',line=dict(color='gray',dash='dash'),name='1:1',hoverinfo='skip'))
    fig.update_layout(height=510,xaxis_title='AERONET',yaxis_title='FastMAPOL',dragmode='lasso',legend=dict(orientation='h'),margin=dict(t=20))
    fig.update_xaxes(type='log' if log else 'linear'); fig.update_yaxes(type='log' if log else 'linear',scaleanchor='x',scaleratio=1)
    return fig

def series(d,x,fields,title,zero=False):
    fig=go.Figure()
    for key,label,color in fields:
        fig.add_trace(go.Scatter(x=d[x],y=d[key],mode='lines+markers',name=label,line=dict(color=color),connectgaps=False))
    if zero: fig.add_hline(y=0,line_dash='dash',line_color='gray')
    fig.update_layout(title=title,height=300,margin=dict(l=35,r=15,t=45,b=30),legend=dict(orientation='h'),xaxis_title='Minimum coverage (%)' if x=='threshold' else 'UTC')
    return fig
