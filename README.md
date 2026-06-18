# High-Fidelity Hertzsprung-Russell (H-R) Diagram Simulator

A computational astrophysics script designed to simulate and visualize stellar populations (Main Sequence, Red Giants, Supergiants, and White Dwarfs) using thermodynamic and spectroscopic relationships.

## 🔭 Key Features
* **Multi-Population Modeling:** Simulates over 2,500 stars across major evolutionary stages based on realistic temperature-luminosity ($T\text{-}L$) correlations.
* **Dual-Axis Spectroscopic Interface:** Integrated a dual-axis framework linking effective temperature ($T_{\text{eff}}$) with Harvard Spectral Classes (O, B, A, F, G, K, M) and their dominant chemical signatures (e.g., Helium II, Balmer lines, Titanium Oxide bands).
* **Color Index Mapping:** Utilizes the $B\text{-}V$ color index formulation mapped to a professional stellar-temperature colormap (`RdYlBu_r`).

## 📊 Scientific Background
The H-R diagram is the cornerstone of modern stellar astrophysics. This simulator models the empirical relationships where:
* Main sequence luminosity scales heavily with temperature: $$L \propto T^{4.5}$$
* Stellar axes are inverted according to observational astronomy standards (hotter stars plotted on the left).

## 📈 Simulation Result
![HR Diagram](detailed_hr_diagram.png)
