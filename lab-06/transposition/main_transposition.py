import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMessageBox
from transposition import Ui_MainWindow
from transposition_cipher import TranspositionCipher

class TranspositionApp(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.cipher = TranspositionCipher()
        
        # Kết nối các nút bấm với hàm xử lý
        self.btn_encrypt.clicked.connect(self.encrypt_data)
        self.btn_decrypt.clicked.connect(self.decrypt_data)

    def get_input_and_key(self):
        text = self.txt_input.toPlainText()
        key_str = self.txt_key.text()
        
        if not text:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập văn bản vào ô Input Text!")
            return None, None
        
        try:
            key = int(key_str)
            if key <= 0:
                raise ValueError
            return text, key
        except ValueError:
            QMessageBox.warning(self, "Cảnh báo", "Key phải là một số nguyên dương!")
            return None, None

    def encrypt_data(self):
        text, key = self.get_input_and_key()
        if text is not None and key is not None:
            try:
                encrypted_text = self.cipher.encrypt(text, key)
                self.txt_output.setPlainText(encrypted_text)
                QMessageBox.information(self, "Thành công", "Mã hóa thành công!")
            except Exception as e:
                QMessageBox.critical(self, "Lỗi", f"Có lỗi xảy ra khi mã hóa: {str(e)}")

    def decrypt_data(self):
        # 1. Lấy key trước
        key_str = self.txt_key.text()
        try:
            key = int(key_str)
            if key <= 0: raise ValueError
        except ValueError:
            QMessageBox.warning(self, "Cảnh báo", "Key phải là một số nguyên dương!")
            return

        # 2. Lấy dữ liệu: Ưu tiên lấy từ Output (nếu vừa mã hóa xong), nếu Output trống thì lấy từ Input
        output_text = self.txt_output.toPlainText()
        input_text = self.txt_input.toPlainText()
        
        text_to_decrypt = output_text if output_text else input_text
        
        if not text_to_decrypt:
            QMessageBox.warning(self, "Cảnh báo", "Không có dữ liệu để giải mã!")
            return
            
        try:
            decrypted_text = self.cipher.decrypt(text_to_decrypt, key)
            
            # Cập nhật lại giao diện cho trực quan:
            # Đẩy đoạn mã hóa lên ô Input để thấy rõ đang giải mã cái gì
            self.txt_input.setPlainText(text_to_decrypt)
            
            # Hiển thị kết quả đã giải mã vào ô Output
            self.txt_output.setPlainText(decrypted_text)
            
            QMessageBox.information(self, "Thành công", "Giải mã thành công!")
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Có lỗi xảy ra khi giải mã: {str(e)}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = TranspositionApp()
    window.show()
    sys.exit(app.exec_())