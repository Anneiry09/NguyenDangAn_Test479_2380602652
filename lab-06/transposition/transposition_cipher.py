import math

class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        # Tính toán lại số cột và các ô trống ở cuối chuỗi
        numOfColumns = int(math.ceil(len(text) / float(key)))
        numOfRows = key
        numOfShadedBoxes = (numOfColumns * numOfRows) - len(text)

        plaintext = [''] * numOfColumns
        col = 0
        row = 0

        for symbol in text:
            plaintext[col] += symbol
            col += 1
            
            # Logic nhảy cột chuẩn xác hơn
            if (col == numOfColumns) or (col == numOfColumns - 1 and row >= numOfRows - numOfShadedBoxes):
                col = 0
                row += 1
                
        return ''.join(plaintext)