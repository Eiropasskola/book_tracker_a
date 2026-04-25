"""Matplotlib grafiki statistikai."""
import os
import tempfile
import matplotlib
matplotlib.use('Agg')  # bez GUI backend, lai darbotos uz Kivy
import matplotlib.pyplot as plt
from datetime import datetime


LV_MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'Mai', 'Jūn',
             'Jūl', 'Aug', 'Sep', 'Okt', 'Nov', 'Dec']


def _get_temp_path(name: str) -> str:
    return os.path.join(tempfile.gettempdir(), f'booktracker_{name}.png')


def _apply_theme(dark: bool):
    if dark:
        plt.style.use('dark_background')
    else:
        plt.style.use('default')


def chart_books_per_month(data: dict, year: int, dark: bool = False) -> str:
    """Bāru grafiks: izlasītās grāmatas pa mēnešiem."""
    _apply_theme(dark)
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=100)
    months = list(range(1, 13))
    counts = [data.get(m, 0) for m in months]

    bars = ax.bar(LV_MONTHS, counts, color='#5E72E4', edgecolor='none')
    ax.set_title(f'Izlasītās grāmatas {year}. gadā', fontsize=14, pad=15)
    ax.set_ylabel('Grāmatu skaits')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(axis='y', alpha=0.3)

    for bar, count in zip(bars, counts):
        if count > 0:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05,
                   str(count), ha='center', fontsize=9)

    path = _get_temp_path('per_month')
    fig.tight_layout()
    fig.savefig(path, transparent=False)
    plt.close(fig)
    return path


def chart_genre_pie(data: dict, dark: bool = False) -> str:
    """Riņķa diagramma: žanru sadalījums."""
    _apply_theme(dark)
    fig, ax = plt.subplots(figsize=(7, 5), dpi=100)

    if not data:
        ax.text(0.5, 0.5, 'Vēl nav datu par žanriem',
               ha='center', va='center', fontsize=12, transform=ax.transAxes)
        ax.axis('off')
    else:
        labels = list(data.keys())
        sizes = list(data.values())
        colors = plt.cm.Set2.colors
        ax.pie(sizes, labels=labels, autopct='%1.0f%%', startangle=90,
              colors=colors, textprops={'fontsize': 10})
        ax.set_title('Žanru sadalījums', fontsize=14, pad=15)

    path = _get_temp_path('genre_pie')
    fig.tight_layout()
    fig.savefig(path, transparent=False)
    plt.close(fig)
    return path


def chart_avg_rating(data: dict, dark: bool = False) -> str:
    """Līniju grafiks: vidējais vērtējums pa gadiem."""
    _apply_theme(dark)
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=100)

    if not data:
        ax.text(0.5, 0.5, 'Vēl nav vērtējumu',
               ha='center', va='center', fontsize=12, transform=ax.transAxes)
        ax.axis('off')
    else:
        years = sorted(data.keys())
        ratings = [data[y] for y in years]
        ax.plot(years, ratings, marker='o', linewidth=2.5, color='#F5365C',
               markersize=10, markerfacecolor='#FB6340')
        ax.set_title('Vidējais vērtējums pa gadiem', fontsize=14, pad=15)
        ax.set_ylabel('Vērtējums (1-5)')
        ax.set_ylim(0, 5.5)
        ax.set_yticks([1, 2, 3, 4, 5])
        ax.grid(alpha=0.3)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        for x, y in zip(years, ratings):
            ax.annotate(f'{y}', (x, y), textcoords='offset points',
                       xytext=(0, 12), ha='center', fontsize=9)

    path = _get_temp_path('avg_rating')
    fig.tight_layout()
    fig.savefig(path, transparent=False)
    plt.close(fig)
    return path


def chart_goal_progress(current: int, target: int, year: int,
                        unit: str = 'grāmatas', dark: bool = False) -> str:
    """Horizontāls progresa bārs gada mērķim."""
    _apply_theme(dark)
    fig, ax = plt.subplots(figsize=(8, 2.5), dpi=100)

    pct = min(100, (current / target * 100) if target > 0 else 0)
    color = '#2DCE89' if pct >= 100 else '#5E72E4' if pct >= 50 else '#FB6340'

    ax.barh([0], [100], color='#E9ECEF', height=0.4)
    ax.barh([0], [pct], color=color, height=0.4)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(['0%', '25%', '50%', '75%', '100%'])
    ax.set_title(f'{year}. g. mērķis: {current} / {target} {unit} ({pct:.0f}%)',
                fontsize=13, pad=10)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)

    path = _get_temp_path(f'goal_{unit}')
    fig.tight_layout()
    fig.savefig(path, transparent=False)
    plt.close(fig)
    return path
