import sys
import os
import api.client as db
from PySide6.QtWidgets import QApplication
from ui.dashboard import DashboardToko

if __name__ == '__main__':
    db.inisialisasi_database()
    
    app = QApplication(sys.argv)
    
    qss_path = os.path.join('assets', 'style.qss')
    if os.path.exists(qss_path):
        with open(qss_path, 'r') as f:
            app.setStyleSheet(f.read())
            
    window = DashboardToko()
    window.show()
    sys.exit(app.exec())