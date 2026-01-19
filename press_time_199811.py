import netCDF4 as nc4
import matplotlib.pyplot as plt
import numpy as np
import numpy.ma as ma
import matplotlib.dates as mdates
from scipy.spatial import distance
from mpl_toolkits.basemap import Basemap
from matplotlib.dates import DayLocator, HourLocator, DateFormatter, drange
from numpy import arange

import pandas as pd
import glob,os
import sys
import datetime  # Python standard library datetime  module
import time
from netCDF4 import Dataset,num2date, date2num  
import xarray as xr

# Create time slice from dates
beg_date = datetime.datetime(year=1998, month=10, day=1, hour=0)
end_date = datetime.datetime(year=1998, month=11, day=30, hour=18)
delta_date = datetime.timedelta(hours=3)

# get dataset xarray
# Create slice variables subset domain
time_slice = slice(beg_date,end_date)
lat_slice = slice(-30, 30)
lon_slice = slice(-180, 180)
lev_slice = slice(12,0.5)

# Select NCEP/NCAR parameter and level
param = 'T'

list_files = list()
list_filesm = list()
list_filesg = list()

cur_date = beg_date

########################################
dirm = "/discover/nobackup/projects/gmao/geos-it/mchattop/GPSRO_test/EXP1/exp_champ/merra2/model_flds/"
colm = "d5124_m2_jan91.inst3_3d_asm_Np."
cur_date = beg_date

while cur_date < end_date:
    file = cur_date.strftime(dirm+colm+"%Y%m%d_%H00z.nc4")
    list_filesm.append(file)
    cur_date += delta_date

#print(list_filesm)
dsm = xr.open_mfdataset(list_filesm)
#print(dsm)

#sys.exit()

# Get data, selecting time, level, lat/lon slice
datam = dsm.T.sel(time=time_slice,
                     lev=lev_slice,
                     lat=lat_slice,
                     lon=lon_slice)
datam['lon']=np.round(datam['lon'],2)
datam['lat']=np.round(datam['lat'],2)
#############################################
dirg = "/discover/nobackup/projects/gmao/geos-it/mchattop/GPSRO_test/EXP1/exp_champ/geosit/model_flds/"
colg = "d5294_geosit_jan98.asm_inst_3hr_glo_L576x361_p42."

cur_date = beg_date

while cur_date < end_date:
    file = cur_date.strftime(dirg+colg+"%Y-%m-%dT%H00Z.nc4")
    #file = cur_date.strftime(dirm+colm+"%Y%m%d_%H00z.nc4")
    list_filesg.append(file)
    cur_date += delta_date

#print(list_filesm)
dsg = xr.open_mfdataset(list_filesg)
#print(dsm)

#sys.exit()

# Get data, selecting time, level, lat/lon slice
datag = dsg.T.sel(time=time_slice,
                     lev=lev_slice,
                     lat=lat_slice,
                     lon=lon_slice)
datag['lon']=np.round(datag['lon'],2)
datag['lat']=np.round(datag['lat'],2)



##############################################
xr.align(datag,datam, join='exact')


#data_sub1 = datag - datam
data_sub1 = datam
#print(data_sub1.values)

print(data_sub1.mean(dim=['lon','lat']))
print(np.log10(data_sub1.coords["lev"]))
############################################
fig, ax = plt.subplots(figsize=(6, 9), ncols=1)

#data_sub1.coords["lev"] = np.log10(data_sub1.coords["lev"])
data_sub1.coords["lev"] = (data_sub1.coords["lev"])
data_sub1.mean(dim=['lon','lat']).plot.contourf(x='time',y='lev',vmin=190,vmax=280,levels=41,cmap=plt.cm.YlOrRd)
#data_sub1.mean(dim=['lon','lat']).plot.contourf(x='time',y='lev',vmin=-1.5,vmax=1.5,levels=41,cmap=plt.cm.bwr)
#data_sub1.mean(dim=['lon','lat']).plot(ax=ax[0], x='time',y='lev')


#ax[0].set_ylim([0, 6])
ax.set_ylim(ax.get_ylim()[::-1])
#ax.set_ylabel('Log P')
ax.axvline(x='1998-11-01 00:00:00',color='gray',alpha=0.3)
#ax.axvline(x='2009-04-16 00:00:00',color='gray',alpha=0.3)

#t_ds.sel(lev=72).mean(dim="time").plot.contourf(x="lon", y="lat", ax=ax[1]);
#t_ds.sel(lev=72).mean(dim="time").plot(x="lon", y="lat", ax=ax[1])
#plt.savefig('diff_geosit_time_30n30s.png',bbox_inches='tight')
plt.tight_layout()
plt.show()
