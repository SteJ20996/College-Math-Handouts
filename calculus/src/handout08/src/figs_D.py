import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
import matplotlib.pyplot as plt

PNG = ROOT + '/preview/figD_png/'; os.makedirs(PNG, exist_ok=True)
def out3d(fig, name, pad=0.05):
    from matplotlib.transforms import Bbox
    fig.canvas.draw()
    buf = np.asarray(fig.canvas.buffer_rgba())
    mask = (buf[:, :, :3] < 245).any(axis=2)
    rows = np.where(mask.any(axis=1))[0]; cols = np.where(mask.any(axis=0))[0]
    H, W = mask.shape; d = fig.dpi
    x0, x1 = cols[0] / d - pad, (cols[-1] + 1) / d + pad
    y0, y1 = (H - rows[-1] - 1) / d - pad, (H - rows[0]) / d + pad
    bb = Bbox([[max(x0, 0), max(y0, 0)], [x1, y1]])
    fig.savefig(PNG + name + '.png', dpi=130, bbox_inches=bb)
    fig.savefig(OUT + name + '.svg', bbox_inches=bb)
    plt.close(fig)

def out(fig, name):
    fig.savefig(PNG + name + '.png', dpi=130, bbox_inches='tight', pad_inches=0.05)
    save(fig, name)

# ---------- own 3D helpers (cross-section solids) ----------

def solid(ax, lo, hi, a, b, shape, perp='x', k=1.0, n=7, hl=None, slab=0.0, ends=True,
          fc=LIGHTBLUE, ec=BLUE, alpha=0.32, slabel=None, sfs=13, soff=(0, 0, 0)):
    ax.computed_zorder = False
    def sect(s):
        l, h = float(lo(s)), float(hi(s))
        pts = xsection_shape(shape, h - l, k)
        if perp == 'x':
            return [(s, l + u, v) for (u, v) in pts]
        return [(l + u, s, v) for (u, v) in pts]
    ss = np.linspace(a, b, 160)
    if perp == 'x':
        outline = [(s, float(lo(s)), 0) for s in ss] + [(s, float(hi(s)), 0) for s in ss[::-1]]
    else:
        outline = [(float(lo(s)), s, 0) for s in ss] + [(float(hi(s)), s, 0) for s in ss[::-1]]
    fl = Poly3DCollection([outline], facecolors=LIGHTGREEN, edgecolors=GREEN, linewidths=1.3, alpha=0.75)
    fl.set_zorder(1); ax.add_collection3d(fl)
    pos = list(np.linspace(a, b, n + 2)[1:-1])
    if ends:
        for e in (a, b):
            if abs(float(hi(e)) - float(lo(e))) > 1e-6:
                pos.append(e)
    polys, fcs, ecs = [], [], []
    for s in pos:
        if hl is not None and abs(s - hl) < 1e-9:
            continue
        polys.append(sect(s)); fcs.append(fc); ecs.append(ec)
    pc = Poly3DCollection(polys, facecolors=fcs, edgecolors=ecs, linewidths=0.9, alpha=alpha)
    pc.set_zorder(2); ax.add_collection3d(pc)
    # top traces
    tops = [sect(s) for s in ss]
    m = len(tops[0])
    idxs = [m // 2] if shape == 'semi' else range(m)
    for idx in idxs:
        tr = [t[idx] for t in tops]
        if all(abs(p[2]) < 1e-12 for p in tr):
            continue
        ax.plot([p[0] for p in tr], [p[1] for p in tr], [p[2] for p in tr], color=ec, lw=1.1, alpha=0.9, zorder=3)
    if hl is not None:
        hp = sect(hl)
        hc = Poly3DCollection([hp], facecolors=ORANGE, edgecolors='#8a3300', linewidths=1.3, alpha=0.92)
        hc.set_zorder(4); ax.add_collection3d(hc)
        if slabel:
            l, h = float(lo(hl)), float(hi(hl))
            if perp == 'x':
                p = (hl + soff[0], (l + h) / 2 + soff[1], soff[2])
            else:
                p = ((l + h) / 2 + soff[0], hl + soff[1], soff[2])
            ax.text(*p, slabel, fontsize=sfs, ha='center', va='center', zorder=10,
                    bbox=dict(fc='white', ec='none', pad=0.5, alpha=0.85))

def floor_axes(ax, xr, yr, fs=13, xlab_off=(0.3, 0, 0), ylab_off=(-0.2, 0.35, 0), ylab=True):
    ax.plot([xr[0], xr[1]], [0, 0], [0, 0], color='k', lw=1.0, zorder=0.5)
    ax.plot([0, 0], [yr[0], yr[1]], [0, 0], color='k', lw=1.0, zorder=0.5)
    ax.text(xr[1] + xlab_off[0], xlab_off[1], xlab_off[2], 'x', fontsize=fs, style='italic', ha='center', va='center')
    if ylab:
        ax.text(ylab_off[0], yr[1] + ylab_off[1], ylab_off[2], 'y', fontsize=fs, style='italic', ha='center', va='center')

def sax(fig, pos, elev, azim, xr, yr, hr):
    ax = fig.add_subplot(*pos, projection='3d')
    ax.view_init(elev=elev, azim=azim); ax.set_axis_off()
    ax.set_xlim(*xr); ax.set_ylim(*yr); ax.set_zlim(*hr)
    ax.set_box_aspect((xr[1]-xr[0], yr[1]-yr[0], hr[1]-hr[0]), zoom=1.35)
    return ax


# ---------- Lesson 7 ----------
SEG = ORANGE

def base2d(figsize, xlim, ylim, xt, yt):
    fig, ax = plt.subplots(figsize=figsize)
    axes(ax, xlim, ylim, xt, yt)
    ax.set_aspect('equal')
    return fig, ax

def seg(ax, p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=SEG, lw=3.2, solid_capstyle='butt', zorder=6)

def wlabel(ax, x, y, txt, fs=11, c='k', ha='center', va='center'):
    ax.text(x, y, txt, fontsize=fs, ha=ha, va=va, color=c, zorder=8,
            bbox=dict(fc='white', ec='none', pad=0.8, alpha=0.9))

def p07_sqrt_base():
    f = lambda x: np.sqrt(x)
    fig, ax = base2d((3.4, 2.4), (-0.4, 4.9), (-0.3, 2.6), range(1, 5), [1, 2])
    between(ax, f, lambda x: 0*x, 0, 4)
    curve(ax, f, 0, 4.4)
    ax.plot([4, 4], [0, 2], color=BLUE, lw=1.6)
    x0 = 2.5
    seg(ax, (x0, 0), (x0, f(x0)))
    bracket(ax, (x0 + 0.35, 0), (x0 + 0.35, f(x0)), r'$s=\sqrt{x}$', side=-1, off=0.62)
    ax.text(4.15, 2.25, r'$y=\sqrt{x}$', fontsize=11, color=BLUE)
    ax.text(x0, -0.05, r'$x$', fontsize=10, ha='center', va='top', color=SEG)
    out(fig, 'p07_sqrt_base')

def p07_disc_base():
    r = 3
    f = lambda x: np.sqrt(np.maximum(r*r - x*x, 0))
    fig, ax = base2d((2.9, 2.9), (-3.9, 3.9), (-3.7, 3.9), [], [])
    for (tx, ty, tt) in ((3.3, -0.38, '3'), (-3.5, -0.38, r'$-3$'), (0.3, 3.35, '3'), (0.38, -3.4, r'$-3$')):
        ax.text(tx, ty, tt, fontsize=10, ha='center', va='center')
    between(ax, f, lambda x: -f(x), -3, 3)
    th = np.linspace(0, 2*np.pi, 300); ax.plot(3*np.cos(th), 3*np.sin(th), color=BLUE, lw=2.0, zorder=3)
    x0 = 1.0
    seg(ax, (x0, -f(x0)), (x0, f(x0)))
    bracket(ax, (x0 + 0.45, -f(x0)), (x0 + 0.45, f(x0)), r'$s$', side=-1, off=0.35)
    ax.text(-1.9, 3.0, r'$x^2+y^2=9$', fontsize=10, color=BLUE, ha='right')
    out(fig, 'p07_disc_base')


def p07_para_base():
    fig, ax = base2d((2.6, 2.5), (-2.7, 2.9), (-0.4, 4.9), [-2, 2], [2])
    between(ax, lambda x: 4 + 0*x, lambda x: x*x, -2, 2)
    curve(ax, lambda x: x*x, -2.25, 2.25)
    ax.plot([-2.4, 2.4], [4, 4], color=BLUE, lw=1.6)
    y0 = 2.5
    seg(ax, (-np.sqrt(y0), y0), (np.sqrt(y0), y0))
    bracket(ax, (-np.sqrt(y0), y0 + 0.42), (np.sqrt(y0), y0 + 0.42), r'$s=2\sqrt{y}$', side=1, off=0.38)
    ax.text(0.9, 4.3, r'$y=4$', fontsize=10, color=BLUE)
    ax.text(1.75, 1.75, r'$y=x^2$', fontsize=10, color=BLUE, ha='left')
    ax.text(-np.sqrt(y0) - 0.08, y0 - 0.32, r'$-\sqrt{y}$', fontsize=10, ha='right')
    ax.text(np.sqrt(y0) + 0.08, y0 - 0.32, r'$\sqrt{y}$', fontsize=10, ha='left')
    out(fig, 'p07_para_base')


def p07_calc_base():
    from scipy.optimize import brentq
    top = lambda x: np.cos(x); bot = lambda x: x*x
    a = brentq(lambda x: np.cos(x) - x*x, 0, 1)
    fig, ax = base2d((3.1, 2.1), (-2.3, 2.15), (-0.35, 1.75), [], [])
    between(ax, top, bot, -a, a)
    curve(ax, top, -1.5, 1.5); curve(ax, bot, -1.25, 1.25, c=RED)
    for xx in (-a, a):
        closedpt(ax, xx, a*a, 'k')
        ax.plot([xx, xx], [0, a*a], color='k', ls=':', lw=1.0)
    ax.text(-a, -0.13, r'$-a$', fontsize=10, ha='center', va='center')
    ax.text(a, -0.13, r'$a$', fontsize=10, ha='center', va='center')
    x0 = 0.35
    seg(ax, (x0, bot(x0)), (x0, top(x0)))
    bracket(ax, (x0 + 0.17, bot(x0)), (x0 + 0.17, top(x0)), r'$s$', side=-1, off=0.13)
    ax.text(-1.58, 0.3, r'$y=\cos x$', fontsize=10, color=BLUE, ha='right')
    ax.text(1.38, 1.45, r'$y=x^2$', fontsize=10, color=RED, ha='left')
    out(fig, 'p07_calc_base')

def p08_shapes():
    fig, axs = plt.subplots(1, 4, figsize=(9.8, 3.0))
    s = 2.0
    def finish(ax, title, formula):
        ax.set_aspect('equal'); ax.axis('off')
        ax.set_xlim(-0.6, 2.8); ax.set_ylim(-1.6, 2.05)
        ax.set_title(title, fontsize=11.5, pad=2)
        ax.text(1.0, -1.25, formula, fontsize=14, ha='center', va='center')
    def baseline(ax):
        ax.plot([-0.3, 2.3], [0, 0], color=GREEN, lw=1.0, ls='--', zorder=1)
        ax.annotate('', xy=(s, -0.3), xytext=(0, -0.3),
                    arrowprops=dict(arrowstyle='<->', color='k', lw=1.2, shrinkA=0, shrinkB=0))
        ax.text(s/2, -0.55, r'$s$', fontsize=12, ha='center', va='center')
    # equilateral
    ax = axs[0]; h = np.sqrt(3)/2*s
    ax.add_patch(Polygon([(0, 0), (s, 0), (s/2, h)], fc=LIGHTBLUE, ec=BLUE, lw=1.6))
    ax.plot([s/2, s/2], [0, h], color='k', ls=':', lw=1.2)
    # height label outside the triangle, with a leader to the dotted height line
    ax.text(1.72, 1.62, r'$\dfrac{\sqrt{3}}{2}s$', fontsize=12, ha='left', va='center')
    ax.annotate('', xy=(s/2 + 0.03, 1.15), xytext=(1.74, 1.45),
                arrowprops=dict(arrowstyle='->', color=GRAY, lw=0.9, shrinkA=0, shrinkB=0))
    ax.text(0.38, 0.92, r'$s$', fontsize=12, ha='right', va='center'); ax.text(1.62, 0.92, r'$s$', fontsize=12, ha='left', va='center')
    baseline(ax); finish(ax, 'Equilateral triangle,\nside on base\n', r'$A=\dfrac{\sqrt{3}}{4}s^2$')
    # leg on base
    ax = axs[1]
    ax.add_patch(Polygon([(0, 0), (s, 0), (s, s)], fc=LIGHTBLUE, ec=BLUE, lw=1.6))
    ax.plot([s - 0.18, s - 0.18, s], [0, 0.18, 0.18], color='k', lw=1.0)
    ax.text(s + 0.1, s/2, r'$s$', fontsize=12, ha='left')
    baseline(ax); finish(ax, 'Isosceles right\ntriangle,\nleg on base', r'$A=\dfrac{1}{2}s^2$')
    # hypotenuse on base
    ax = axs[2]
    ax.add_patch(Polygon([(0, 0), (s, 0), (s/2, s/2)], fc=LIGHTBLUE, ec=BLUE, lw=1.6))
    d = 0.16 / np.sqrt(2)
    ax.plot([s/2 - d, s/2, s/2 + d], [s/2 - d, s/2 - 2*d, s/2 - d], color='k', lw=1.0)
    ax.plot([s/2, s/2], [0, s/2 - 2*d], color='k', ls=':', lw=1.2)
    ax.text(s/2 + 0.06, 0.3, r'$\dfrac{s}{2}$', fontsize=11, ha='left', va='center')
    ax.text(0.3, 0.72, r'$\dfrac{s}{\sqrt{2}}$', fontsize=11, ha='right', va='center')
    ax.text(1.7, 0.72, r'$\dfrac{s}{\sqrt{2}}$', fontsize=11, ha='left', va='center')
    baseline(ax); finish(ax, 'Isosceles right\ntriangle,\nhypotenuse on base', r'$A=\dfrac{1}{4}s^2$')
    # semicircle
    ax = axs[3]
    th = np.linspace(0, np.pi, 100)
    ax.add_patch(Polygon(list(zip(s/2 + s/2*np.cos(th), s/2*np.sin(th))), fc=LIGHTBLUE, ec=BLUE, lw=1.6))
    ax.plot([s/2, s/2 + s/2*np.cos(0.9)], [0, s/2*np.sin(0.9)], color='k', lw=1.2)
    ax.plot([s/2], [0], 'ko', ms=3)
    ax.text(s/2 + 0.42, 0.25, r'$\dfrac{s}{2}$', fontsize=11, ha='left', va='center')
    baseline(ax); finish(ax, 'Semicircle,\ndiameter on base\n', r'$A=\dfrac{\pi}{8}s^2$')
    fig.subplots_adjust(wspace=0.16)
    out(fig, 'p08_shapes')

def p08_equi_base():
    top = lambda x: 4 - x*x; bot = lambda x: x + 2
    fig, ax = base2d((2.7, 2.2), (-2.9, 2.5), (-0.6, 4.8), [-1, 1], [])
    ax.set_aspect('auto')
    between(ax, top, bot, -2, 1)
    curve(ax, top, -2.25, 1.6); curve(ax, bot, -2.6, 1.6, c=RED)
    closedpt(ax, -2, 0, 'k'); closedpt(ax, 1, 3, 'k')
    x0 = -0.5
    seg(ax, (x0, bot(x0)), (x0, top(x0)))
    bracket(ax, (x0 - 0.4, bot(x0)), (x0 - 0.4, top(x0)), r'$s$', side=-1, off=-0.28)
    ax.text(-1.5, 3.4, r'$y=4-x^2$', fontsize=10, color=BLUE, ha='right')
    ax.text(1.05, 4.0, r'$y=x+2$', fontsize=10, color=RED, ha='left')
    ax.text(-2.1, 0.4, r'$(-2,0)$', fontsize=10, ha='right')
    ax.text(1.6, 2.85, r'$(1,3)$', fontsize=10, ha='left', va='center')
    out(fig, 'p08_equi_base')


def p08_leg_base():
    fig, ax = base2d((3.0, 2.8), (-0.6, 4.9), (-1.6, 2.9), [3, 4], [1, 2])
    betweeny(ax, lambda y: y + 2, lambda y: y*y, -1, 2)
    yy = np.linspace(-1.15, 2.15, 300)
    ax.plot(yy*yy, yy, color=BLUE, lw=2.2, zorder=3)
    yy = np.linspace(-1.3, 2.35, 300)
    ax.plot(yy + 2, yy, color=RED, lw=2.2, zorder=3)
    y0 = 1.2
    seg(ax, (y0*y0, y0), (y0 + 2, y0))
    bracket(ax, (y0*y0, y0 + 0.38), (y0 + 2, y0 + 0.38), r'$s$', side=1, off=0.22)
    ax.text(0.12, 1.6, r'$x=y^2$', fontsize=10, color=BLUE, ha='left')
    ax.text(3.75, 1.2, r'$x=y+2$', fontsize=10, color=RED, ha='left')
    closedpt(ax, 4, 2, 'k'); closedpt(ax, 1, -1, 'k')
    ax.text(3.5, 2.45, r'$(4,2)$', fontsize=10, ha='center')
    ax.text(1.45, -1.2, r'$(1,-1)$', fontsize=10, ha='left', va='center')
    out(fig, 'p08_leg_base')

def p08_frq_base():
    from scipy.optimize import brentq
    top = lambda x: 4 - x*x; bot = lambda x: np.exp(x)
    a = brentq(lambda x: top(x) - bot(x), -2.5, -1.5); b = brentq(lambda x: top(x) - bot(x), 0.5, 1.5)
    fig, ax = base2d((2.6, 2.2), (-2.7, 2.1), (-0.5, 4.8), [-1, 1], [])
    ax.set_aspect('auto')
    between(ax, top, bot, a, b)
    curve(ax, top, -2.25, 1.6); curve(ax, bot, -2.6, 1.55, c=RED)
    closedpt(ax, a, bot(a), 'k'); closedpt(ax, b, bot(b), 'k')
    x0 = 0.0
    seg(ax, (x0, bot(x0)), (x0, top(x0)))
    bracket(ax, (x0 + 0.3, bot(x0)), (x0 + 0.3, top(x0)), r'$s$', side=-1, off=0.22)
    ax.text(-1.25, 3.45, r'$y=4-x^2$', fontsize=10, color=BLUE, ha='right')
    ax.text(1.62, 4.15, r'$y=e^x$', fontsize=10, color=RED, ha='left')
    wlabel(ax, -0.85, 1.8, r'$R$', fs=12)
    out(fig, 'p08_frq_base')



def sfig(name, figsize, elev, azim, xr, yr, hr, fl, lo, hi, a, b, shape, perp, hl, k=1.0, n=7,
         slabel='$s$', soff=(0, 0, 0), zoom=1.25, extra=None, flk={}, alpha=0.32):
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection='3d')
    ax.view_init(elev=elev, azim=azim); ax.set_axis_off()
    ax.set_xlim(*xr); ax.set_ylim(*yr); ax.set_zlim(*hr)
    ax.set_box_aspect((xr[1]-xr[0], yr[1]-yr[0], hr[1]-hr[0]), zoom=zoom)
    floor_axes(ax, *fl, **flk)
    solid(ax, lo, hi, a, b, shape, perp=perp, k=k, n=n, hl=hl, slabel=slabel, soff=soff, alpha=alpha)
    if extra: extra(ax)
    out3d(fig, name)

def p07_sqrt_solid():
    sfig('p07_sqrt_solid', (5.0, 4.0), 28, -110, (-0.3, 4.9), (-0.4, 2.3), (0, 2.1), ((0, 4.6), (0, 2.5)),
         lambda x: 0*x, np.sqrt, 0, 4, 'square', 'x', 2.5, soff=(0, 0, -0.25))

def p07_pyramid():
    sfig('p07_pyramid', (5.0, 4.0), 30, -110, (-0.3, 6.4), (-3.3, 3.4), (0, 6.1), ((0, 6.8), (-3.4, 3.6)),
         lambda x: -x/2, lambda x: x/2, 0, 6, 'square', 'x', 4.0, n=5, soff=(0, 0, -0.5))

def p07_disc_solid():
    f = lambda x: np.sqrt(np.maximum(9 - x*x, 0))
    sfig('p07_disc_solid', (5.0, 4.0), 28, -58, (-3.2, 3.2), (-3.2, 3.3), (0, 6.1), ((-3.6, 3.8), (-3.4, 3.6)),
         lambda x: -f(x), f, -3, 3, 'square', 'x', 1.5, soff=(0, 0, -0.5), flk={'ylab': False})

def p07_para_solid():
    sfig('p07_para_solid', (5.0, 4.0), 24, -20, (-2.3, 2.5), (-0.3, 4.4), (0, 4.1), ((-2.6, 2.3), (0, 4.6)),
         lambda y: -np.sqrt(y), np.sqrt, 0, 4, 'square', 'y', 2.5, soff=(0, 0, -0.4))

def p07_rect_solid():
    sfig('p07_rect_solid', (5.0, 4.0), 28, -110, (-0.3, 4.9), (-0.4, 2.3), (0, 4.1), ((0, 4.6), (0, 2.5)),
         lambda x: 0*x, np.sqrt, 0, 4, 'rect', 'x', 2.5, k=2.0, soff=(0, 0, -0.3))

def p08_equi_solid():
    sfig('p08_equi_solid', (5.0, 4.0), 25, -50, (-2.4, 1.6), (-0.3, 4.4), (0, 2.2), ((-2.6, 1.9), (0, 4.6)),
         lambda x: x + 2, lambda x: 4 - x*x, -2, 1, 'equi', 'x', -0.5, soff=(0, 0, -0.3))

def p08_leg_solid():
    # higher, more frontal view and fewer, slightly stronger sections, so the base and one triangle read clearly
    sfig('p08_leg_solid', (5.0, 4.0), 33, -62, (-0.3, 4.4), (-1.3, 2.4), (0, 2.4), ((-0.5, 4.6), (-1.5, 2.6)),
         lambda y: y*y, lambda y: y + 2, -1, 2, 'rtri_leg', 'y', 1.2, n=5, soff=(0, 0, -0.25), alpha=0.4)

def _semi_ylab(ax):
    # The far end of the y-axis is hidden behind the dome, so its label would show faintly through the
    # orange section. Run the axis on past the dome and put the label on top of everything.
    ax.plot([0, 0], [2.6, 3.65], [0, 0], color='k', lw=1.0, zorder=0.5)
    ax.text(0, 3.95, 0, 'y', fontsize=13, style='italic', ha='center', va='center', zorder=11)

def p08_semi_solid():
    f = lambda x: np.sqrt(np.maximum(4 - x*x, 0))
    sfig('p08_semi_solid', (5.0, 4.0), 25, -60, (-2.2, 2.2), (-2.2, 2.3), (0, 2.2), ((-2.5, 2.7), (-2.4, 2.6)),
         lambda x: -f(x), f, -2, 2, 'semi', 'x', 0.8, n=9, soff=(0, 0, -0.3), flk={'ylab': False}, extra=_semi_ylab)


if __name__ == '__main__':
    import sys as _s
    names = _s.argv[1:] or [n for n in list(globals()) if n.startswith('p0')]
    for n in names: globals()[n]()
