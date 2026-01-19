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
omf_msk1,omf1,bkg_mean1,obs_mean1,bkg_std1,obs_std1 = [],[],[],[],[],[]
omf_msk2,omf2,bkg_mean2,obs_mean2,bkg_std2,obs_std2 = [],[],[],[],[],[]
omf_msk3,omf3,bkg_mean3,obs_mean3,bkg_std3,obs_std3 = [],[],[],[],[],[]
omf_msk4,omf4,bkg_mean4,obs_mean4,bkg_std4,obs_std4 = [],[],[],[],[],[]
omf_msk5,omf5,bkg_mean5,obs_mean5,bkg_std5,obs_std5 = [],[],[],[],[],[]
omf_msk6,omf6,bkg_mean6,obs_mean6,bkg_std6,obs_std6 = [],[],[],[],[],[]

omf_msk1m,omf1m,bkg_mean1m,obs_mean1m,bkg_std1m,obs_std1m = [],[],[],[],[],[]
omf_msk2m,omf2m,bkg_mean2m,obs_mean2m,bkg_std2m,obs_std2m = [],[],[],[],[],[]
omf_msk3m,omf3m,bkg_mean3m,obs_mean3m,bkg_std3m,obs_std3m = [],[],[],[],[],[]
omf_msk4m,omf4m,bkg_mean4m,obs_mean4m,bkg_std4m,obs_std4m = [],[],[],[],[],[]
omf_msk5m,omf5m,bkg_mean5m,obs_mean5m,bkg_std5m,obs_std5m = [],[],[],[],[],[]
omf_msk6m,omf6m,bkg_mean6m,obs_mean6m,bkg_std6m,obs_std6m = [],[],[],[],[],[]

omf_mean1,omf_mean2,omf_mean3,omf_mean4,omf_mean5 = [],[],[],[],[]
omf_mean1m,omf_mean2m,omf_mean3m,omf_mean4m,omf_mean5m = [],[],[],[],[]
fp_iasi_metopb_cnt,fpp_iasi_metopb_cnt = [],[]

#-----1. FPP ----------------------------------- 
indir = 'fpp/f5421_fpp.diag_iasi_metop-b'
for cdate in gt.get_ndate_timeseries(2025080100,2025083118):
  try:  
    ro1 = ncd.obs_template(indir+'_ges.$yyyy$mm${dd}_${hh}z.nc4',startdate=cdate,enddate=cdate)
    obs = ro1.v('Observation')
    used = ro1.v('QC_Flag')
    chn = ro1.v('Channel_Index')
    lat = ro1.v('Latitude')
    lon = ro1.v('Longitude')
    omf1 = ro1.v('Obs_Minus_Forecast_adjusted')
    omf1_b = ro1.v('Obs_Minus_Forecast_unadjusted')

    #msk1 = ((used==7)&(chn==8)&(lat<60.0)&(lat>-60.0))
    msk1 = ((used==53)|(used==-53))&(chn==200)&((lat<90.0)&(lat>60.0))&((lon<350.0)&(lon>290.0))
    ro1.set_mask(msk1)
    ro1.use_mask(True)
    omf_msk1 = (omf1[msk1])

    cnt_tmp = len(omf_msk1)
    #print(lon)
    
    #fpp_iasi_metopb_cnt.append(np.nanmean(omf_msk1))
    fpp_iasi_metopb_cnt.append(np.sum(cnt_tmp))
    #print(fpp_iasi_metopb_cnt)
  except:
    #fpp_iasi_metopb_cnt.append(NaN)
    fpp_iasi_metopb_cnt.append(NaN)

#-----2. FP ----------------------------------- 
indir = 'fp/f5295_fp.diag_iasi_metop-b'
for cdate in gt.get_ndate_timeseries(2025080100,2025083118):
  try:  
    ro2 = ncd.obs_template(indir+'_ges.$yyyy$mm${dd}_${hh}z.nc4',startdate=cdate,enddate=cdate)
    obs = ro2.v('Observation')
    used = ro2.v('QC_Flag')
    chn = ro2.v('Channel_Index')
    lat = ro2.v('Latitude')
    lon = ro2.v('Longitude')
    omf1 = ro2.v('Obs_Minus_Forecast_adjusted')
    omf1_b = ro2.v('Obs_Minus_Forecast_unadjusted')

    #msk1 = ((used==7)&(chn==8)&(lat<60.0)&(lat>-60.0))
    msk1 = ((used==53)|(used==-53))&(chn==200)&((lat<90.0)&(lat>60.0))&((lon<350.0)&(lon>290.0))
    ro2.set_mask(msk1)
    ro2.use_mask(True)
    omf_msk1 = (omf1[msk1])

    cnt_tmp = len(omf_msk1)
    fp_iasi_metopb_cnt.append(np.sum(cnt_tmp))
    #fp_iasi_metopb_cnt.append(np.nanmean(omf_msk1))
  except:
    fp_iasi_metopb_cnt.append(NaN)      
#-------------------------------------------------------------------------------
#print(hirs_metopa_cnt,hirs_n19_cnt)
df1 = pd.DataFrame(zip(fpp_iasi_metopb_cnt,fp_iasi_metopb_cnt),columns=['fpp_iasi_metopb_cnt','fp_iasi_metopb_cnt'])

df1['time'] = pd.date_range('2025-08-01 00:00:00', '2025-08-31 18:00:00', freq='6h')
df1 = df1.set_index('time')
print(df1.index)

#sys.exit()
fig, (ax1) = plt.subplots(1)
start, end = '2025-08-01', '2025-08-31'

p1,= ax1.plot(df1.loc[start:end, 'fpp_iasi_metopb_cnt'],color='red')
p2,= ax1.plot(df1.loc[start:end, 'fp_iasi_metopb_cnt'],color='blue')
#p2,= ax1.plot(df1.loc[start:end, 'hirs_n19'],color='blue')
#p3,= ax1.plot(df2.loc[start:end, 'm2_amsuan18'],color='orange')
#p4,= ax1.plot(df2.loc[start:end, 'm2_amsuametopa'],color='purple')
#p5 = ax1.scatter(x=df2.index, y=df2['m2_sond_temp'],color='green',s=10)
#p6,= ax1.plot(df5.loc[start:end, 'm2_amsuaaqua'],color='gray')
#p6 = ax1.scatter(x=df5.index,y=df5['m2_sond_temp'],color='gray',s=8)

#ax1.set_ylabel('Obs K',fontsize=8)
ax1.set_title('IASI MetOp-B CHANNEL 200 QC=7 (Rej obs: cloudy)',fontsize=8)
#ax1.set_ylim([4000,8000])

#p1,= ax2.plot(df4.loc[start:end, 'm2_amsuaaqua'],color='red')
#p2,= ax2.plot(df4.loc[start:end, 'm2_amsuan15'],color='blue')
#p3,= ax2.plot(df4.loc[start:end, 'm2_amsuan18'],color='orange')
#p4,= ax2.plot(df4.loc[start:end, 'm2_amsuametopa'],color='purple')
#p5,= ax2.plot(df4.loc[start:end, 'm2_sond_temp'],color='green')
#ax2.axhline(y=0,color='gray',alpha=0.3)
#ax2.set_ylabel('Bkg (std) K',fontsize=8)
#ax2.set_title('MERRA-2 OMF (K)',fontsize=8)
#ax2.set_ylim([227,236])


fig.legend([p1,p2],['fpp','fp'],loc='upper right', prop={'size':8},ncol=2)
#ax1.set_title('CH220 AIRS BIAS: Std/StdDev (K)')

fig.autofmt_xdate()
plt.tight_layout()
plt.savefig('fpp_fp_qc53_cnt_iasimetop-b_ch200.png')
plt.show()

