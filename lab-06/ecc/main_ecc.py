import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMessageBox
from ecc import Ui_MainWindow
from ecc_cipher import ECCCipher

class ECCApp(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.ecc_cipher = ECCCipher()
        
        # Kết nối các nút bấm với hàm xử lý tương ứng
        self.btn_key.clicked.connect(self.generate_keys)
        self.btn_sign.clicked.connect(self.sign_data)
        self.btn_verify.clicked.connect(self.verify_data) # Nút này trên UI của bạn đang hiển thị text là "Information"
        
    def generate_keys(self):
        try:
            self.ecc_cipher.generate_keys()
            QMessageBox.information(self, "Thành công", "Đã tạo cặp khóa Private/Public Key thành công!")
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Lỗi tạo khóa: {str(e)}")

    def sign_data(self):
        info = self.txt_infor.toPlainText()
        if not info:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập thông tin vào ô Information để ký!")
            return
        try:
            sk, _ = self.ecc_cipher.load_keys()
            signature = self.ecc_cipher.sign(info, sk)
            # Chuyển chữ ký dạng bytes sang chuỗi hex để hiển thị lên màn hình
            self.txt_signature.setPlainText(signature.hex())
            QMessageBox.information(self, "Thành công", "Ký dữ liệu thành công!")
        except FileNotFoundError:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy khóa. Vui lòng bấm 'Generate Key' trước.")
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Lỗi khi ký: {str(e)}")

    def verify_data(self):
        info = self.txt_infor.toPlainText()
        signature_hex = self.txt_signature.toPlainText().strip()
        
        if not info or not signature_hex:
            QMessageBox.warning(self, "Cảnh báo", "Cần có cả Information và Signature để xác thực!")
            return
        
        try:
            # Chuyển ngược chuỗi hex trên màn hình về lại bytes
            signature_bytes = bytes.fromhex(signature_hex)
            _, vk = self.ecc_cipher.load_keys()
            
            # Xác thực chữ ký
            is_valid = self.ecc_cipher.verify(info, signature_bytes, vk)
            
            if is_valid:
                QMessageBox.information(self, "Kết quả", "Chữ ký HỢP LỆ! Dữ liệu nguyên vẹn.")
            else:
                QMessageBox.warning(self, "Kết quả", "Chữ ký KHÔNG HỢP LỆ! Dữ liệu đã bị thay đổi hoặc sai chữ ký.")
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Định dạng chữ ký không đúng (phải là chuỗi hex hợp lệ).")
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Lỗi khi xác thực: {str(e)}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = ECCApp()
    window.show()
    sys.exit(app.exec_())