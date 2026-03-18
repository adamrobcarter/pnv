import libmobility_diffusion
import joblib
memory = joblib.Memory('./cache', verbose=0)

def run_simulation(phi, Lx, Ly, t_final=10):
    a = 1.0
    mg = 0.0592  # m*g, in pN
    # if args.nograv:
        # mg = 0

    kbt = 0.0041419464  # aJ -> 300K
    eta = 1.4e-3 # Pa s = kg m / s

    dt = 0.01
    t_save = 1

    output_directory = run_simulation_internal(
        a, mg, Lx, Ly, kbt, eta, phi, dt, t_final, t_save,
        solver_name = 'Self',
        z_trap_width=a/2,
        z_trap_position=0,
        disable_lubrication=True,
        gravity=True,
        theta=10,
        wall = 'open',
    )

    data_ryker, metadata = libmobility_diffusion.analyse.read_output(output_directory)

    drift, drift_unc = libmobility_diffusion.analyse.get_drift(data_ryker, metadata)
    print(f"drift: {drift} +/- {drift_unc}")
    drift *= -1

    data = libmobility_diffusion.analyse.ryker_to_trackpy(data_ryker, metadata)
    print(data.shape)
    print(metadata)

    return data, metadata, drift

@memory.cache
def run_simulation_internal(
        a, mg, Lx, Ly, kbt, eta, phi, dt, t_final, t_save, solver_name, z_trap_width=None, z_trap_position=None,
        wall=None, wall_sep=0.0, initial_distribution='flat', disable_lubrication=False, gravity=True, theta=0
    ):
    output_directory = libmobility_diffusion.main(a, mg, Lx, Ly, kbt, eta, phi, dt, t_final, t_save, solver_name, z_trap_width=z_trap_width, z_trap_position=z_trap_position,
         wall=wall, wall_sep=wall_sep, initial_distribution=initial_distribution, disable_lubrication=disable_lubrication, gravity=gravity, theta=theta)
    
    return output_directory

    # results = countoscope.calculate_N1N2(
    #     data=particles,
    #     frame_deltas=frame_deltas,
    #     window_size_x=window_size_x, window_size_y=window_size_y, 
    #     box_sizes_x=box_sizes_x, box_sizes_y=box_sizes_y,
    #     sep_sizes_x=sep_sizes_x, sep_sizes_y=sep_sizes_y,
    #     # skip_processing=skip_processing,
    #     return_counts=save_counts,
    #     # return_histograms=False,
    # )

    # output = dict(
    #     filename=output_file_name,
    #     box_sizes_x=box_sizes_x, box_sizes_y=box_sizes_y,
    #     sep_sizes_x=sep_sizes_x, sep_sizes_y=sep_sizes_y,
    #     time_step=time_step, particle_diameter=particle_diameter,
    #     particle_diameter_calced=particle_diameter_calced, computation_time=time.time()-t0,
    #     pack_frac=data.get('pack_frac'), density=data.get('density', common.calc_density(particles, window_size_x, window_size_y, data.get('dimension', 2))),
    #     pack_frac_given=data.get('pack_frac_given'), max_time_hours=data.get('max_time_hours'),
    #     window_size_x=window_size_x, window_size_y=window_size_y, pixel_size=data.get('pixel_size'),
    #     **results._asdict(),
    #     **extra_to_save
    # )