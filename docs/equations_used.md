# Mathematical Equations

## IPMSM dq-Axis Model

### Voltage Equations
```
vd = Rs*id + Ld*(did/dt) - omega_r*Lq*iq
vq = Rs*iq + Lq*(diq/dt) + omega_r*(Ld*id + lambda_m)
```

### Torque Equation
```
Te = (3/2)*P*[lambda_m*iq + (Ld - Lq)*id*iq]
```

### Mechanical Dynamics
```
J*(domega_r/dt) = Te - Tl - B*omega_r
dtheta_r/dt = omega_r
```

## Control Law

### PI Controller (Baseline)
```
vd = Kp_d*(id_ref - id) + Ki_d*integral(id_ref - id)
vq = Kp_q*(iq_ref - iq) + Ki_q*integral(iq_ref - iq)
```

### Neural Network Controller
The NN controller learns a mapping:
```
[vd, vq] = f_NN(id, iq, id_ref, iq_ref, omega_r, theta_r, history)
```

## Symbols

- `Rs`: Stator resistance (Ω)
- `Ld, Lq`: d- and q-axis inductances (H)
- `lambda_m`: Permanent magnet flux linkage (Wb)
- `P`: Number of pole pairs
- `J`: Moment of inertia (kg⋅m²)
- `B`: Viscous friction coefficient (N⋅m⋅s/rad)
- `omega_r`: Rotor speed (rad/s)
- `theta_r`: Rotor position (rad)
- `Te`: Electromagnetic torque (N⋅m)
- `Tl`: Load torque (N⋅m)

