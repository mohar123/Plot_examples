import netCDF4 as nc4
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import numpy.ma as ma
import colormaps
from numpy import *
from scipy.stats import mode
from scipy.interpolate import griddata
import gmao_tools as gt
import ncdiag as ncd
import matplotlib.mlab as mlab
import datetime
from datetime import datetime, timedelta
import matplotlib.dates as mdates
from netCDF4 import Dataset,num2date
import sys

msk1,msk2,msk3,diff1,diff2,diff3 = [],[],[],[],[],[]
omf_msk1,omf1,omf_mean1,omf_std1 = [],[],[],[]
omf_msk2,omf2,omf_mean2,omf_std2 = [],[],[],[]
omf_msk3,omf3,omf_mean3,omf_std3 = [],[],[],[]


# Shortwave platforms (airs_aqua)
indir = '/discover/nobackup/projects/gmao/geos-it/mchattop/radiance/m21c_radiance_checks/ssw_2013/e5303_m21c_jan08.diag_amsua_n18'

for cdate in gt.get_ndate_timeseries(2012120100,2013013118):
    ro1 = ncd.obs_template(indir+'_ges.$yyyy$mm${dd}_${hh}z.nc4',startdate=cdate,enddate=cdate)
    obs = ro1.v('Observation')
    used = ro1.v('QC_Flag')
    chn = ro1.v('Channel_Index')
    lat = ro1.v('Latitude')
    omf1 = ro1.v('Obs_Minus_Forecast_adjusted')
    #omf1_b = ro1.v('Obs_Minus_Forecast_unadjusted')

    msk1 = ((used==0)&(chn==10)&(lat<90.0)&(lat>60.0)) 
    ro1.set_mask(msk1)
    ro1.use_mask(True)

    obs_msk1 = (obs[msk1])
    obs_tmp = np.mean(obs_msk1)
    omf_mean1.append(obs_tmp)
#-----------------------------------------------------------------------------------------
indir = '/discover/nobackup/projects/gmao/geos-it/mchattop/radiance/m21c_radiance_checks/ssw_2013/e5303_m21c_jan08.diag_amsua_aqua'
for cdate in gt.get_ndate_timeseries(2012120100,2013013118):
    ro1 = ncd.obs_template(indir+'_ges.$yyyy$mm${dd}_${hh}z.nc4',startdate=cdate,enddate=cdate)
    obs = ro1.v('Observation')
    used = ro1.v('QC_Flag')
    chn = ro1.v('Channel_Index')
    lat = ro1.v('Latitude')
    omf1 = ro1.v('Obs_Minus_Forecast_adjusted')

    msk1 = ((used==0)&(chn==10)&(lat<90.0)&(lat>60.0)) 
    ro1.set_mask(msk1)
    ro1.use_mask(True)

    obs_msk1 = (obs[msk1])
    obs_tmp = np.mean(obs_msk1)  
    omf_mean2.append(obs_tmp)

#sys.exit()    
#----------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------
df1 = pd.DataFrame(zip(omf_mean1,omf_mean2),columns=['obs_n18_amsua','obs_aqua_amsua'])
print(df1)

#print(np.nanmean(diff1), np.nanstd(diff1))
#print(np.nanmean(diff2), np.nanstd(diff2))
#print(np.nanmean(diff3), np.nanstd(diff3))
#sys.exit()

df1['time'] = pd.date_range('2012-12-01 00:00:00', '2013-01-31 18:00:00', freq='6H')
df1 = df1.set_index('time')
print(df1.index)

fig, (ax1) = plt.subplots(1)
start, end = '2012-12-01', '2013-01-31'

p1,= ax1.plot(df1.loc[start:end, 'obs_n18_amsua'],color='red')
p2,= ax1.plot(df1.loc[start:end, 'obs_aqua_amsua'],color='green')
#p3,= ax1.plot(df1.loc[start:end, 'diff_mean_n16_ch12'],color='orange')
ax1.set_ylabel('BT Observation (K)')
ax1.set_xlabel('Days')
#ax1.set_ylim([-1,1])
fig.legend([p1,p2],['AMSU-A N18','AMSU-A AQUA'],loc='upper left', prop={'size':8})
ax1.set_title('Channle 10 (Peaking at approx. 50 hPa)')
#ax1.axvline(x='2012-12-31 12:00:00',color='gray',alpha=0.3)
#ax1.axhline(y=240,color='gray',alpha=0.3)
ax1.axvline(x=pd.to_datetime('2013-01-06'),color='gray',alpha=0.3)
ax1.axvline(x=pd.to_datetime('2013-01-20'),color='gray',alpha=0.3)

fig.autofmt_xdate()
plt.tight_layout()
plt.savefig('obs_amsuach10_n18_aqua_2013.png')
plt.show()

