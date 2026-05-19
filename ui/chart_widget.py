from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class DashboardChart(FigureCanvas):
    def __init__(self, parent=None):
        self.fig = Figure(figsize=(11, 3.5), dpi=100, facecolor='#ffffff')
        self.ax_bar = self.fig.add_subplot(121)
        self.ax_line = self.fig.add_subplot(122)
        super().__init__(self.fig)
        self.setParent(parent)

    def update_charts(self, data_bar, data_line):
        self.ax_bar.clear()
        self.ax_line.clear()
        
        self.ax_bar.set_facecolor('#ffffff')
        self.ax_line.set_facecolor('#ffffff')

        if data_bar:
            kat, pen = zip(*data_bar)
            pen_m = [p / 1_000_000 for p in pen]
            bars = self.ax_bar.bar(kat, pen_m, color='#3b82f6', width=0.35, zorder=3)
            self.ax_bar.set_title("Total Pendapatan per Kategori (Rp)", fontsize=10, weight='bold', color='#1e293b', loc='left')
            self.ax_bar.grid(axis='y', linestyle='--', alpha=0.5, color='#e2e8f0', zorder=0)
            for b in bars:
                self.ax_bar.annotate(f'{b.get_height():.1f}M', xy=(b.get_x() + b.get_width()/2, b.get_height()),
                                     xytext=(0, 4), textcoords="offset points", ha='center', fontsize=8, weight='bold')

        if data_line:
            kat_l, qty_l = zip(*data_line)
            self.ax_line.plot(kat_l, qty_l, color='#10b981', marker='o', linewidth=2, zorder=3)
            self.ax_line.fill_between(kat_l, qty_l, color='#10b981', alpha=0.1)
            self.ax_line.set_title("Kuantitas Terjual (Line Trend)", fontsize=10, weight='bold', color='#1e293b', loc='left')
            self.ax_line.grid(axis='y', linestyle='--', alpha=0.5, color='#e2e8f0', zorder=0)
            for i, txt in enumerate(qty_line := qty_l):
                self.ax_line.annotate(f'{txt}', (kat_l[i], qty_l[i]), xytext=(0,6), textcoords="offset points", ha='center', fontsize=8, weight='bold')

        for ax in [self.ax_bar, self.ax_line]:
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['left'].set_color('#e2e8f0')
            ax.spines['bottom'].set_color('#e2e8f0')
            ax.tick_params(axis='both', labelsize=8, colors='#64748b')

        self.fig.tight_layout(pad=2.0)
        self.draw()