
# Ghost Drift Theory — Semantic Energy Landscape Demo

This repository contains an interactive **Streamlit** demo of the semantic energy function
from the **Ghost Drift Integration (GDI)** model.

---

## Overview

The semantic energy function is defined as:

\[
\phi(s) = -\log\left[\alpha e^{-\|s - \mu_1\|^2} + (1 - \alpha) e^{-\|s - \mu_2\|^2}\right]
\]

Where:
- **μ₁, μ₂** represent semantic nuclei (centers)
- **α** is a mixture weight controlling their relative influence
- **ĝ** is the normalized jump direction from μ₁ to μ₂
- **s\*** is the unique coherence point minimizing φ(s)

This demo visualizes:
1. The 2D contour of φ(s) with μ₁, μ₂, and s\*
2. The profile of φ(s) along the jump direction ĝ
3. The profile of φ(s) along a direction orthogonal to ĝ

You can interactively adjust μ₁, μ₂, and α to explore how they affect the energy landscape and coherence point.

---

## Live Demo

You can run this demo online (coming soon via Streamlit Cloud) or locally as follows.

---

## Run Locally

```bash
git clone https://github.com/yourusername/gdt_semantic_energy_demo.git
cd gdt_semantic_energy_demo
pip install -r requirements.txt
streamlit run gdt_demo_app.py
```

---

## Example Screenshots

![φ(s) contour](screenshot_phi_contour.png)
![g-direction profile](screenshot_phi_g.png)
![orthogonal profile](screenshot_phi_orthogonal.png)

---

## Author

Developed as part of ongoing research into the **Ghost Drift Theory**, a novel mathematical framework connecting semantic energy landscapes, unique coherence points, and jump direction structures.

---

## License

MIT License
