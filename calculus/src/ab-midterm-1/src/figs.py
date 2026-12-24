# Figures for the AP Calculus AB midterm (Units 1-4). All drawn here; English only.
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from figlib import *
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG = ROOT + '/preview/'; os.makedirs(PNG, exist_ok=True)
def both(fig, name):
    fig.savefig(PNG + name + '.png', dpi=110, bbox_inches='tight', pad_inches=0.05)
    save(fig, name)

# Q2: graph of g. g = x+2 on [-3,2) with a hole at (-1,1) and g(-1)=3; g(2)=1; g = 5-x on (2,5].
def q02():
    fig, ax = plt.subplots(figsize=(3.6, 3.0))
    axes(ax, (-3.6, 5.6), (-1.7, 5.0), xticks=range(-3, 6), yticks=range(-1, 5))
    curve(ax, lambda x: x + 2, -3, 2)
    curve(ax, lambda x: 5 - x, 2, 5)
    closedpt(ax, -3, -1)
    openpt(ax, -1, 1); closedpt(ax, -1, 3)
    openpt(ax, 2, 4); openpt(ax, 2, 3); closedpt(ax, 2, 1)
    closedpt(ax, 5, 0)
    ax.text(3.6, 2.0, r'$y = g(x)$', color=BLUE, fontsize=11)
    both(fig, 'q02_g')

# Q7: graph of f on [-4,5]: corner at -2, jump at 1, corner at 3, vertical tangent at 4.
def q07():
    fig, ax = plt.subplots(figsize=(3.8, 3.0))
    axes(ax, (-4.6, 5.6), (-1.8, 5.6), xticks=range(-4, 6), yticks=range(-1, 6))
    curve(ax, lambda x: x + 5, -4, -2)
    curve(ax, lambda x: -2/3*(x + 2) + 3, -2, 1)
    curve(ax, lambda x: (x - 1)**2 - 1, 1, 3)
    curve(ax, lambda x: 4 + np.cbrt(x - 4), 3, 5)
    closedpt(ax, -4, 1); closedpt(ax, 1, 1); openpt(ax, 1, -1); closedpt(ax, 5, 5)
    ax.text(-3.9, 3.4, r'$y = f(x)$', color=BLUE, fontsize=11)
    both(fig, 'q07_f')

# Q24: cone-shaped tank, vertex down.
def q24():
    fig, ax = plt.subplots(figsize=(2.9, 2.9))
    ax.set_xlim(-4.2, 4.2); ax.set_ylim(-0.7, 6.0); ax.set_aspect('equal'); ax.axis('off')
    R, H, h = 3, 5, 2.4; r = R*h/H
    ax.add_patch(Polygon([(-r, h), (0, 0), (r, h)], closed=True, fc=LIGHTBLUE, ec='none', alpha=0.8, zorder=1))
    ax.plot([-R, 0, R], [H, 0, H], color='k', lw=1.6, zorder=3)
    t = np.linspace(0, 2*np.pi, 200)
    ax.plot(R*np.cos(t), H + 0.35*np.sin(t), color='k', lw=1.4, zorder=3)
    ax.plot(r*np.cos(t), h + 0.17*np.sin(t), color=BLUE, lw=1.2, zorder=3)
    ax.annotate('', xy=(R, H + 0.75), xytext=(0, H + 0.75), arrowprops=dict(arrowstyle='<->', lw=1.0))
    ax.text(R/2, H + 0.85, r'$3$ m', ha='center', va='bottom', fontsize=11)
    ax.annotate('', xy=(3.7, H), xytext=(3.7, 0), arrowprops=dict(arrowstyle='<->', lw=1.0))
    ax.text(3.82, H/2, r'$5$ m', ha='left', va='center', fontsize=11)
    ax.plot([0, 0], [0, h], color=GRAY, ls='--', lw=1.0, zorder=4)
    ax.text(0.12, h/2, r'$h$', fontsize=12, style='italic', va='center')
    ax.plot([0, r], [h, h], color=RED, lw=1.2, zorder=4); ax.text(r/2, h + 0.22, r'$r$', color=RED, fontsize=12, ha='center')
    both(fig, 'q24_cone')

# FRQ 1: balloon rising above launch point L; observer O on level ground 150 m from L.
def frq1():
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    ax.set_xlim(-0.6, 7.0); ax.set_ylim(-0.7, 4.8); ax.set_aspect('equal'); ax.axis('off')
    O, L, B = (0, 0), (5, 0), (5, 3.3)
    ax.plot([-0.4, 6.9], [0, 0], color='k', lw=1.2)
    ax.plot([5, 5], [0, 3.3], color=GRAY, ls='--', lw=1.1)
    ax.plot([0, 5], [0, 3.3], color=BLUE, lw=1.4)
    ax.add_patch(Circle((5, 3.75), 0.42, fc='#f2b8b0', ec=RED, lw=1.2, zorder=4))
    ax.plot([4.75, 5.0, 5.25], [3.42, 3.18, 3.42], color=RED, lw=0.8, zorder=3)
    ax.add_patch(Rectangle((4.88, 3.05), 0.24, 0.16, fc=RED, ec=RED, zorder=4))
    w = Wedge((0, 0), 1.0, 0, np.degrees(np.arctan2(3.3, 5)), fill=False, ec='k', lw=0.9); ax.add_patch(w)
    ax.text(1.15, 0.28, r'$\theta$', fontsize=12)
    ax.annotate('', xy=(5, -0.4), xytext=(0, -0.4), arrowprops=dict(arrowstyle='<->', lw=1.0))
    ax.text(2.5, -0.5, r'$150$ m', ha='center', va='top', fontsize=11)
    ax.text(5.15, 1.6, r'$h(t)$', fontsize=12, va='center')
    ax.plot([0], [0], 'o', color='k', ms=4); ax.text(-0.1, 0.12, 'observer', ha='right', va='bottom', fontsize=9.5)
    ax.text(5.18, 0.1, 'launch point', ha='left', va='bottom', fontsize=9.5)
    both(fig, 'frq1_balloon')

for f in (q02, q07, q24, frq1): f()
print('ok')
