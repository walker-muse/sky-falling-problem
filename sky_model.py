import numpy as np, json, pathlib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sizes=np.array([10,20,50,140,1000,10000.]); years=np.array([10,75,1000,20000,600000,100_000_000.])
annual=1/years; lifetime=1-np.exp(-80*annual)
res={'asteroids':[{'size_m':float(s),'years_per_event':float(y),'annual_probability':float(a),'lifetime80_probability':float(l)} for s,y,a,l in zip(sizes,years,annual,lifetime)],
'debris_individual_annual_upper':1e-11,'debris_collective_2024':[0.045,0.098],'hydrogen_loss_kg_s':3.0}
pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2))
fig,ax=plt.subplots(figsize=(7,3.4)); ax.loglog(sizes,years,'o-'); ax.set_xlabel('Asteroid diameter (m)'); ax.set_ylabel('Years per impact, Earth'); ax.grid(True,which='both',alpha=.3); fig.tight_layout(); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_asteroid.pdf'); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_asteroid.png',dpi=220); plt.close(fig)
labels=['Debris casualty, individual','140 m asteroid anywhere','50 m asteroid anywhere','Debris casualty, someone','10 m asteroid anywhere']
vals=[1e-11,1/20000,1/1000,0.07,0.1]
fig,ax=plt.subplots(figsize=(7,3.4)); ax.barh(labels[::-1],vals[::-1]); ax.set_xscale('log'); ax.set_xlabel('Probability per year'); fig.tight_layout(); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_compare.pdf'); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_compare.png',dpi=220); plt.close(fig)
print(res)
