import xarray as xr
import numpy as np

num_mem = 1000

path = '/scratch/hpcl-cli185/sbungard_05/e3sm_run/UQ/ensembles/20260714_global_ICB20TRCNPRDCTCBC_US-BZS_fullspinup/'

param_names = ['flnr', 'slatop', 'leaf_long', 'rootb_par', 'frootcn', 'froot_leaf', 'leafcn']
soil_param = ['PCT_CLAY','PCT_SAND']
pft_num = [0,2]


# initialize xarray struct
ds = xr.Dataset(
    data = np.nan,
    coords = {
    'ens_mem': range(1,num_mem+1),
    'pft': pft_num
}
)

param_alt = {}

for mem in range(1,num_mem+1):
    dir_name = 'g' + str(100000 + mem)[1:]
    ens_surf = xr.open_dataset(path+dir_name+'/surfdata_'+dir_name[1:]+'.nc')
    ens_param = xr.open_dataset(path+dir_name+'/clm_params_'+dir_name[1:]+'.nc')

    for param in soil_param:
        ds[param].loc(dict(ens_mem=mem,pft=0)) = ens_surf[param].values

    for pft in pft_num[1:]:

        for param in param_names:
            ds[param].loc(dict(ens_mem=mem,pft=pft)) = ens_param[param].sel(pft=pft).values

ds.to_netcdf('changed_params.nc')