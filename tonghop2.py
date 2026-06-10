import logging

class InvalidAmountError(Exception):
    """Raised when the transaction amount is invalid (<= 0)."""
    pass

class InsufficientBalanceError(Exception):
    """Raised when balance is insufficient for a transfer."""
    pass

class Wallet:
    """A simulated MoMo wallet with deposit, transfer, and balance check."""

    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        """Deposit money into the wallet."""
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")
        self.balance += amount
        logging.info(f"Deposit successful: +{amount} VND. Current Balance: {self.balance}")
        return self.balance

    def transfer(self, phone: str, amount: float):
        """Transfer money to another phone number."""
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")
        if amount > self.balance:
            raise InsufficientBalanceError(
                f"Attempted to transfer {amount} VND with balance {self.balance} VND."
            )
        if len(phone) != 10 or not phone.isdigit():
            raise ValueError("Invalid phone number format.")

        if amount >= 10_000_000:
            logging.warning(f"High value transaction detected: {amount} VND to {phone}")

        self.balance -= amount
        logging.info(f"Transfer successful: -{amount} VND to {phone}. Current Balance: {self.balance}")
        return self.balance

    def get_balance(self):
        """Return current wallet balance."""
        logging.info(f"Balance checked. Current Balance: {self.balance}")
        return self.balance

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("===============================================")

def read_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
    try:
        with open("momo_transactions.log", "r", encoding="utf-8") as f:
            lines = f.readlines()
            if not lines:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                return
            for i, line in enumerate(lines[-5:], 1):
                print(f"{i}. {line.strip()}")
    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")

if __name__ == "__main__":
    wallet = Wallet()

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            print("\n--- NẠP TIỀN VÀO VÍ ---")
            try:
                amount = float(input("Nhập số tiền cần nạp: "))
                wallet.deposit(amount)
                print(f"Nạp tiền thành công: +{amount:,} VND")
                print(f"Số dư hiện tại: {wallet.get_balance():,} VND")
            except ValueError:
                print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
                logging.error("ValueError: Invalid numeric input for deposit.")
            except InvalidAmountError as e:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(str(e))

        elif choice == "2":
            print("\n--- CHUYỂN TIỀN ---")
            phone = input("Nhập số điện thoại người nhận: ")
            try:
                amount = float(input("Nhập số tiền cần chuyển: "))
                wallet.transfer(phone, amount)
                print(f"Chuyển tiền thành công tới số điện thoại {phone}.")
                print(f"Số tiền đã chuyển: {amount:,} VND")
                print(f"Số dư còn lại: {wallet.get_balance():,} VND")
            except ValueError:
                print("Lỗi: Vui lòng nhập số tiền hợp lệ hoặc số điện thoại đúng định dạng.")
                logging.error("ValueError: Invalid numeric input for transfer.")
            except InvalidAmountError as e:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(str(e))
            except InsufficientBalanceError as e:
                print("Giao dịch thất bại: Số dư của bạn không đủ.")
                print(f"Số dư hiện tại: {wallet.get_balance():,} VND")
                logging.error(str(e))

        elif choice == "3":
            read_logs()

        elif choice == "4":
            print("\n--- SỐ DƯ VÍ MOMO ---")
            print(f"Số dư hiện tại: {wallet.get_balance():,} VND")

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ.")
            logging.info("System shutdown")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5.")