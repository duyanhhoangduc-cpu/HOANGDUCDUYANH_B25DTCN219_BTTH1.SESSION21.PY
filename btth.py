import logging

class InvalidAmountError(Exception):
    """Raised when amount <= 0."""
    pass

class InsufficientBalanceError(Exception):
    """Raised when balance is not enough."""
    pass


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Wallet:
    """MoMo Wallet."""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """Deposit money."""

        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

    def transfer(self, phone, amount):
        """Transfer money."""

        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        self.balance -= amount


def display_menu():
    """Display menu."""

    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("=====================================")


def deposit_money(wallet):
    """Deposit money into wallet."""

    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = float(
                input("Nhập số tiền cần nạp: ")
            )

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: "
                f"+{amount:,.0f} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,.0f} VND"
            )

            logging.info(
                f"Deposit successful: +{amount:.0f} VND. "
                f"Current Balance: {wallet.balance:.0f}"
            )

            break

        except ValueError:
            print(
                "Lỗi: Vui lòng nhập số tiền hợp lệ."
            )

            logging.error(
                "ValueError: Invalid numeric input for deposit."
            )

        except InvalidAmountError:
            print(
                "Lỗi: Số tiền giao dịch phải lớn hơn 0."
            )

            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {amount} VND."
            )


def transfer_money(wallet):
    """Transfer money."""

    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not (phone.isdigit() and len(phone) == 10):
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = float(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount:.0f} VND to {phone}"
            )

        logging.info(
            f"Transfer successful: "
            f"-{amount:.0f} VND to {phone}. "
            f"Current Balance: {wallet.balance:.0f}"
        )

        print(
            f"\nChuyển tiền thành công tới số điện thoại "
            f"{phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,.0f} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,.0f} VND"
        )

    except InvalidAmountError:
        print(
            "Lỗi: Số tiền giao dịch phải lớn hơn 0."
        )

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {amount} VND."
        )

    except InsufficientBalanceError:
        print(
            "Giao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,.0f} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer "
            f"{amount:.0f} VND with balance "
            f"{wallet.balance:.0f} VND."
        )

    except ValueError:
        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )


def view_logs():
    """Display last 5 logs."""

    print(
        "\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---"
    )

    try:
        with open(
            "momo_transactions.log",
            "r",
            encoding="utf-8"
        ) as file:

            logs = file.readlines()

            for index, line in enumerate(
                logs[-5:], start=1
            ):
                print(
                    f"{index}. {line.strip()}"
                )

    except FileNotFoundError:
        print(
            "Chưa có lịch sử giao dịch nào "
            "trong hệ thống."
        )


def check_balance(wallet):
    """Display balance."""

    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{wallet.balance:,.0f} VND"
    )

    logging.info(
        f"Balance checked. "
        f"Current Balance: {wallet.balance:.0f}"
    )


def main():
    """Main program."""

    wallet = Wallet()

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            deposit_money(wallet)

        elif choice == "2":
            transfer_money(wallet)

        elif choice == "3":
            view_logs()

        elif choice == "4":
            check_balance(wallet)

        elif choice == "5":

            logging.info(
                "System shutdown"
            )

            print(
                "Cảm ơn bạn đã sử dụng dịch vụ."
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()