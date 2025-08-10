
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Ghost Drift – Semantic Energy Demo", layout="centered")

st.title("Ghost Drift Theory: Semantic Energy φ(s) — Interactive Demo")
st.markdown("""
This app visualizes the semantic energy function  
\\[
\\phi(s) = -\\log\\big(\\alpha\\,e^{-\\|s-\\mu_1\\|^2} + (1-\\alpha)\\,e^{-\\|s-\\mu_2\\|^2}\\big)
\\]
from the Ghost Drift Integration (GDI) model.

- **μ₁, μ₂**: semantic nuclei (centers)
- **α**: mixture weight
- **ĝ**: normalized jump direction from μ₁ to μ₂
- **s\\***: approximate minimizer (grid search)
""")

with st.sidebar:
    st.header("Parameters")
    alpha = st.slider("alpha (weight for μ₁)", 0.0, 1.0, 0.5, 0.01)
    mu1x = st.slider("μ₁.x", -5.0, 5.0, -1.5, 0.1)
    mu1y = st.slider("μ₁.y", -5.0, 5.0, 0.0, 0.1)
    mu2x = st.slider("μ₂.x", -5.0, 5.0, 1.5, 0.1)
    mu2y = st.slider("μ₂.y", -5.0, 5.0, 0.5, 0.1)
    xmin, xmax = st.slider("x-range", -8.0, 8.0, (-4.0, 4.0), 0.1)
    ymin, ymax = st.slider("y-range", -8.0, 8.0, (-4.0, 4.0), 0.1)
    res = st.select_slider("grid resolution", options=[201, 301, 401], value=301)

mu1 = np.array([mu1x, mu1y], dtype=float)
mu2 = np.array([mu2x, mu2y], dtype=float)

def phi(s):
    s = np.asarray(s)
    t1 = alpha * np.exp(-np.sum((s - mu1)**2, axis=-1))
    t2 = (1 - alpha) * np.exp(-np.sum((s - mu2)**2, axis=-1))
    return -np.log(t1 + t2)

# Grid & phi
x = np.linspace(xmin, xmax, res)
y = np.linspace(ymin, ymax, res)
X, Y = np.meshgrid(x, y)
S = np.stack([X, Y], axis=-1)
Phi = phi(S)
min_idx = np.unravel_index(np.argmin(Phi), Phi.shape)
s_star = np.array([X[min_idx], Y[min_idx]])
phi_star = float(Phi[min_idx])

# Jump direction g_hat
g = mu2 - mu1
g_norm = float(np.linalg.norm(g))
g_hat = np.array([1.0, 0.0]) if g_norm == 0 else g / g_norm
v_hat = np.array([-g_hat[1], g_hat[0]])

# Plot 1: contour with μ1, μ2, s*
fig1 = plt.figure(figsize=(6,5))
levels = np.linspace(np.nanmin(Phi), np.nanpercentile(Phi, 95), 20)
cs = plt.contourf(X, Y, Phi, levels=levels)
plt.colorbar(cs, label="φ(s)")
plt.scatter([mu1[0]], [mu1[1]], marker='o', label="μ₁")
plt.scatter([mu2[0]], [mu2[1]], marker='s', label="μ₂")
plt.scatter([s_star[0]], [s_star[1]], marker='*', s=120, label="s* (min)")
plt.xlabel("x"); plt.ylabel("y")
plt.title("Semantic energy φ(s): contour with μ₁, μ₂, and s*")
plt.legend()
plt.tight_layout()
st.pyplot(fig1)

# Slices
t = np.linspace(-4.0, 4.0, 401)
curve_g = np.array([mu1 + ti*g_hat for ti in t])
phi_g = phi(curve_g)
curve_v = np.array([mu1 + ti*v_hat for ti in t])
phi_v = phi(curve_v)

# Plot 2: along g
fig2 = plt.figure(figsize=(6,4))
plt.plot(t, phi_g)
idx_min_g = int(np.argmin(phi_g))
plt.scatter([t[idx_min_g]], [phi_g[idx_min_g]], marker='*', s=100, label="minimum")
plt.xlabel("t (along ĝ)"); plt.ylabel("φ(μ₁ + t·ĝ)")
plt.title("φ along the jump direction g (from μ₁)")
plt.legend()
plt.tight_layout()
st.pyplot(fig2)

# Plot 3: orthogonal to g
fig3 = plt.figure(figsize=(6,4))
plt.plot(t, phi_v)
plt.xlabel("t (along v̂)"); plt.ylabel("φ(μ₁ + t·v̂)")
plt.title("φ along a direction orthogonal to g (from μ₁)")
plt.tight_layout()
st.pyplot(fig3)

# Summary
st.subheader("Summary")
st.write({
    "alpha": float(alpha),
    "mu1": mu1.tolist(),
    "mu2": mu2.tolist(),
    "g": g.tolist(),
    "||g||": g_norm,
    "g_hat": g_hat.tolist(),
    "s*": s_star.tolist(),
    "phi(s*)": phi_star
})
st.caption("Tip: Move μ₁/μ₂ and α to see how s* and the landscape change.")

