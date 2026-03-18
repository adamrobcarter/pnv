import simulate, pnv
import matplotlib.pyplot as plt
import numpy as np

def test_N1N2(request):
    data, metadata, drift = simulate.run_simulation(phi=0.1, Lx=500, Ly=500, t_final=100)
    box_sizes = np.array([1, 2, 4])
    frame_deltas = np.array(list(range(100)))

    results = pnv.run_pnv(
        data[:, [0, 1, 3]], # supply x,y,t columns to countoscope
        metadata, 
        box_sizes = box_sizes,
        frame_deltas = frame_deltas,
    )

    t = frame_deltas * metadata['t_save']
    
    fig, ax = plt.subplots()
    for i in range(box_sizes.size):
        ax.plot(t, results.N1N2[i], label=f'L={box_sizes[i]:.1f}')

    ax.legend()
    ax.set_xlabel('t')
    ax.set_ylabel(r'$\langle N_1N_2 - N_2N_1 \rangle$')

    fig.savefig(f'figures/{request.node.name}.png')
    print(f'saved figures/{request.node.name}.png')


def test_F(request):
    phis = np.array([0.01, 0.02, 0.05, 0.1, 0.2])
    box_sizes = np.linspace(0.5, 7, num=25)

    results = []

    for phi in phis:
        print()
        print()
        print()
        print('doing phi =', phi)
        data, metadata, v = simulate.run_simulation(phi=phi, Lx=500, Ly=500, t_final=100)
        frame_deltas = [0, 1]

        res = pnv.run_pnv(
            data[:, [0, 1, 3]], # supply x,y,t columns to countoscope
            metadata, 
            box_sizes = box_sizes,
            frame_deltas = frame_deltas,
        )
        results.append(res)

    F     = np.zeros((phis.size, box_sizes.size))
    F_unc = np.zeros((phis.size, box_sizes.size))
    
    for phi_i in range(phis.size):
        for box_size_i in range(box_sizes.size):
            N1N2     = results[phi_i].N1N2    [box_size_i, 1]
            N1N2_unc = 0 #results[phi_i].N1N2_std[box_size_i, 1]
            L = box_sizes[box_size_i]
            N0 = results[phi_i].N_mean[box_size_i]
            dt = metadata['t_save']
            
            F    [phi_i, box_size_i] = N1N2     * L / (N0 * dt * v[0])
            F_unc[phi_i, box_size_i] = N1N2_unc * L / (N0 * dt * v[0])
    
    fig, ax = plt.subplots()
    
    for phi_i in range(phis.size):
        ax.errorbar(box_sizes, F[phi_i, :], yerr=F_unc[phi_i, :],
                    label=f'φ={phis[phi_i]}', color=plt.cm.viridis(phi_i / (phis.size - 1)),
                    marker='o')

    ax.legend()
    ax.set_xlabel(r'$L/a$')
    ax.set_ylabel(r'$F$')

    fig.savefig(f'figures/{request.node.name}.png')
    print(f'saved figures/{request.node.name}.png')