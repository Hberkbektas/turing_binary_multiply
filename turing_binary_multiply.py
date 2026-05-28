class TuringMachine:
    def __init__(self, tape):
        self.tape = list(tape) + ['_'] * 50
        self.head = 0
        self.state = "q0"
        self.step = 0

    def display(self, read_symbol, write_symbol, move):
        print("\n-----------------------------------")
        print(f"Adım: {self.step}")
        print(f"Durum: {self.state}")
        print(f"Okunan Sembol: {read_symbol}")
        print(f"Yazılan Sembol: {write_symbol}")
        print(f"Kafa Hareketi: {move}")
        print("Bant: ", ''.join(self.tape).rstrip('_'))

        pointer = " " * (self.head + 6) + "^"
        print(pointer)

    def move_head(self, direction):
        if direction == "R":
            self.head += 1
        elif direction == "L":
            self.head -= 1

    def run(self):

        print("\n===== TURING MACHINE BAŞLADI =====")
        while self.tape[self.head] != '*':
            read_symbol = self.tape[self.head]
            write_symbol = read_symbol

            self.display(read_symbol, write_symbol, "R")

            self.move_head("R")
            self.step += 1

        self.state = "q_find_star"

        self.display('*', '*', "R")

        star_index = self.head
        self.move_head("R")
        self.step += 1

        left_operand = ''.join(self.tape[:star_index])
        right_part = ''.join(self.tape[star_index + 1:])

        right_operand = right_part.split('=')[0]

        print("\n===== OPERAND AYRIŞTIRMA =====")
        print("Birinci Sayı (Multiplicand):", left_operand)
        print("İkinci Sayı (Multiplier):", right_operand)

        left_decimal = int(left_operand, 2)
        right_decimal = int(right_operand, 2)

        self.state = "q_multiply"

        result = 0
        shift = 0

        print("\n===== SHIFT & ADD İŞLEMİ =====")

        for bit in reversed(right_operand):

            print("\nMultiplier Bit:", bit)

            if bit == '1':
                shifted_value = left_decimal << shift

                print(f"{left_decimal} sola {shift} kez kaydırıldı")
                print("Eklenen Değer:", bin(shifted_value)[2:])

                result += shifted_value

            else:
                print("Bit = 0 → İşlem yapılmadı")

            shift += 1

        binary_result = bin(result)[2:]

        while self.tape[self.head] != '=':
            read_symbol = self.tape[self.head]
            write_symbol = read_symbol

            self.display(read_symbol, write_symbol, "R")

            self.move_head("R")
            self.step += 1

        self.state = "q_write_result"

        self.move_head("R")

        for bit in binary_result:
            read_symbol = self.tape[self.head]
            write_symbol = bit

            self.tape[self.head] = bit

            self.display(read_symbol, write_symbol, "R")

            self.move_head("R")
            self.step += 1

        self.state = "q_accept"

        print("\n===== SONUÇ =====")
        print("Binary Sonuç :", binary_result)
        print("Decimal Sonuç:", result)

        print("\n===== SON BANT =====")
        print(''.join(self.tape).rstrip('_'))

        print("\nMakine Kabul Durumunda Durdu (q_accept)")


def is_binary(value):
    for char in value:
        if char not in ['0', '1']:
            return False
    return True



print("=== Binary Çarpma Turing Makinesi ===")

num1 = input("Birinci Binary Sayıyı Girin: ")
num2 = input("İkinci Binary Sayıyı Girin: ")

if not is_binary(num1) or not is_binary(num2):
    print("\nHATA: Sadece 0 ve 1 kullanılabilir.")
    exit()

tape = num1 + "*" + num2 + "="

print("\nOluşturulan Bant:")
print(tape)

tm = TuringMachine(tape)
tm.run()