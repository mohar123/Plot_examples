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
import matplotlib.cm as cm
from matplotlib.ticker import MaxNLocator
from mpl_toolkits.basemap import Basemap
import matplotlib as mpl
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
omf_std1,omf_std2,omf_std3,omf_std4,omf_std5 = [],[],[],[],[]
omf_bias1,omf_bias2,omf_bias3,omf_bias4,omf_bias5 = [],[],[],[],[]
lat1,lon1,lat2,lon2,lat3,lon3,lat4,lon4=[],[],[],[],[],[],[],[]
lon1m,lat1m,lon2m,lat2m,lon3m,lat3m = [],[],[],[],[],[]
#sys.exit()
#----1. HIRS4-MetOp-A------------------------
indir = 'geosit_rad_obs_jan08/d5294_geosit_jan08.diag_hirs4_metop-a'
#for cdate in gt.get_ndate_timeseries(2013010500,2013010500):
for cdate in gt.get_ndate_timeseries(2007052100,2007052100):
  #try:  
    ro1 = ncd.obs_template(indir+'_ges.$yyyy$mm${dd}_${hh}z.nc4',startdate=cdate,enddate=cdate)
    obs = ro1.v('Observation')
    used = ro1.v('QC_Flag')
    chn = ro1.v('Channel_Index')
    lat = ro1.v('Latitude')
    lon = ro1.v('Longitude')
    omf1 = ro1.v('Obs_Minus_Forecast_adjusted')
    omf1_b = ro1.v('Obs_Minus_Forecast_unadjusted')

    msk1 = ((chn==8)&(lat<90.0)&(lat>-90.0)) 
    ro1.set_mask(msk1)
    ro1.use_mask(True)
    lat1 = (lat[msk1])
    lon1 = (lon[msk1])
    omf_msk1 = (omf1_b[msk1])
    omf_msk1[omf_msk1==9.9999998e+10]=np.nan
    #omf_msk1 = (obs[msk1])    
    #omf_msk1[omf_msk1==1.e+11]=np.nan
    omf_msk1m.append(omf_msk1)
    lat1m.append(lat1)
    lon1m.append(lon1)
mhs_omf=[]
mhs_lat=[]
mhs_lon=[]

#flatten the arrays:
mhs_omf = np.concatenate([x.ravel() for x in omf_msk1m])
mhs_lat = np.concatenate([x.ravel() for x in lat1m])
mhs_lon = np.concatenate([x.ravel() for x in lon1m])

#-----2. HIRS4 MetOp-A----------------------------------
indir = 'geosit_rad_obs_jan08/d5294_geosit_jan08.diag_hirs4_metop-a'
#for cdate in gt.get_ndate_timeseries(2013010500,2013010500):
for cdate in gt.get_ndate_timeseries(2007052100,2007052100):
  #try:  
    ro1 = ncd.obs_template(indir+'_ges.$yyyy$mm${dd}_${hh}z.nc4',startdate=cdate,enddate=cdate)
    obs = ro1.v('Observation')
    used = ro1.v('QC_Flag')
    chn = ro1.v('Channel_Index')
    lat = ro1.v('Latitude')
    lon = ro1.v('Longitude')
    omf1 = ro1.v('Obs_Minus_Forecast_adjusted')
    omf1_b = ro1.v('Obs_Minus_Forecast_unadjusted')

    msk1 = ((chn==8)&(lat<90.0)&(lat>-90.0)) 
    ro1.set_mask(msk1)
    ro1.use_mask(True)
    lat2 = (lat[msk1])
    lon2 = (lon[msk1])    
    omf_msk2 = (omf1[msk1])
    omf_msk2[omf_msk2==9.9999998e+10]=np.nan
    #omf_msk2 = (obs[msk1])    
    #omf_msk2[omf_msk2==1.e+11]=np.nan
    omf_msk2m.append(omf_msk2)
    lat2m.append(lat2)
    lon2m.append(lon2)
hirs_omf=[]
hirs_lat=[]
hirs_lon=[]

#flatten the arrays:
hirs_omf = np.concatenate([x.ravel() for x in omf_msk2m])
hirs_lat = np.concatenate([x.ravel() for x in lat2m])
hirs_lon = np.concatenate([x.ravel() for x in lon2m])

#-------------------------------------------------------------------------
cm = colormaps.colormaps()
cmap = cm.newjet_centergray

fig = plt.figure(figsize=(8,6))
#fig =  plt.figure()
plt.subplot(211)
m = Basemap(llcrnrlon=0,llcrnrlat=-90,urcrnrlon=360,urcrnrlat=90,projection='mill')
#m = Basemap(llcrnrlon=240,llcrnrlat=0,urcrnrlon=300,urcrnrlat=40,projection='mill')
#m = Basemap(projection='mill',lon_0=0,resolution='c')
m.drawcoastlines(linewidth=1.)
#project latlon into map space
x1, y1 = m(mhs_lon,mhs_lat)
col = mhs_omf
#cm = colormaps.colormaps()
#cmap = cm.newjet_centergray
cmap = mpl.cm.PRGn
bounds = np.linspace(-4.,4.,21)
norm = plt.matplotlib.colors.BoundaryNorm(bounds, cmap.N)
sc1 = m.scatter(x1, y1, marker='.', s=10,edgecolor='None', c=col, norm=norm, cmap=cmap)
plt.title('GEOSIT MetOp-A HIRS4 Channel8 OMF(K) (NO QC+NO BC): 20070521 00Z',fontsize = 8)
cb = plt.colorbar(sc1 , cmap=cmap, norm=norm, spacing='proportional', ticks=bounds, boundaries=bounds, format='%3.1f',orientation='horizontal', pad=0.02,fraction=0.07)
cb.ax.tick_params(labelsize=6)
#cb.set_label(label='OMF (K)',fontsize = 8)

plt.subplot(212)
m = Basemap(llcrnrlon=0,llcrnrlat=-90,urcrnrlon=360,urcrnrlat=90,projection='mill')
#m = Basemap(llcrnrlon=240,llcrnrlat=0,urcrnrlon=300,urcrnrlat=40,projection='mill')
#m = Basemap(projection='mill',lon_0=0,resolution='c')
m.drawcoastlines(linewidth=1.)
#project latlon into map space
x3, y3 = m(hirs_lon,hirs_lat)
col = hirs_omf
#cm = colormaps.colormaps()
#cmap = cm.newjet_centergray
#bounds = np.linspace(-1.,1.,21)
#bounds = np.linspace(236,246,21)
cmap = mpl.cm.PRGn
bounds = np.linspace(-4.,4.,21)
norm = plt.matplotlib.colors.BoundaryNorm(bounds, cmap.N)
sc3 = m.scatter(x3, y3, marker='.', s=10,edgecolor='None', c=col, norm=norm, cmap=cmap)
cb = plt.colorbar(sc3 , cmap=cmap, norm=norm, spacing='proportional', ticks=bounds, boundaries=bounds, format='%3.1f',orientation='horizontal', pad=0.02,fraction=0.07)
#plt.title('FP OMF=%i'%(cnt2), fontsize = 7.)
cb.ax.tick_params(labelsize=6)
#cb.set_label(label='OMF (K)',fontsize = 8)
plt.title('GEOSIT MetOp-A HIRS4 Channel8 OMF(K) (NO QC+BC) : 20070521 00Z',fontsize = 8)

plt.subplots_adjust(bottom=0.3)
plt.tight_layout()
plt.savefig('geosit_hirs8_spatial_noqcnobc_noqcbc_2007052100.png')
plt.show()

sys.exit()
