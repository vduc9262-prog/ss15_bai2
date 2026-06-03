atm_vault_balance = 50000000 
user_account_balance = 10000000


def render_balance():
    print('--- SỐ DƯ TÀI KHOẢN ---')
    print(f'Tài khoản của bạn: {user_account_balance:,} VND')
    print(f'(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND')


def deposit_money(amount):
    global atm_vault_balance
    global user_account_balance

    user_account_balance += amount
    atm_vault_balance += amount

    return True


def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = amount + fee

    if amount % 50000 != 0:
        return "INVALID_AMOUNT", fee, total_deduction

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", fee, total_deduction

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", fee, total_deduction

    return "OK", fee, total_deduction


def execute_withdrawal(total_deduction, amount_to_dispense):
    global atm_vault_balance
    global user_account_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense


while True:
    choice_input = input("""============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4): """)

    if not choice_input.isdigit():
        print("Lỗi: Vui lòng nhập số hợp lệ.")
        continue

    choice = int(choice_input)

    match choice:
        case 1:
            render_balance()

        case 2:
            print("--- NẠP TIỀN ---")
            amount_input = input("Nhập số tiền muốn nạp: ")
            if not amount_input.isdigit():
                print("Lỗi: Vui lòng nhập số hợp lệ.")
                continue

            amount = int(amount_input)
            if amount <= 0:
                print("Số tiền không hợp lệ")
                continue

            deposit_money(amount)
            print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")

        case 3:
            print("\n--- RÚT TIỀN ---")
            amount_input = input("Nhập số tiền cần rút: ")
            if not amount_input.isdigit():
                print("Lỗi: Vui lòng nhập số hợp lệ.")
                continue

            amount = int(amount_input)
            if amount <= 0:
                print("Số tiền không hợp lệ")
                continue

            status, fee, total_deduction = check_withdrawal_rules(amount)

            if status == "INVALID_AMOUNT":
                print("Số tiền rút phải là bội số của 50,000")

            elif status == "INSUFFICIENT_FUNDS":
                print("Giao dịch thất bại: Tài khoản không đủ số dư.")

            elif status == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")

            else:
                print("Giao dịch đang xử lý...")
                execute_withdrawal(total_deduction, amount)
                print(f"Phí giao dịch: {fee:,} VND")
                print(f"Bạn đã rút thành công {amount:,} VND.")
                print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

        case 4:
            print("Cảm ơn bạn đã sử dụng dịch vụ. Hẹn gặp lại!")
            break

        case _:
            print("Vui lòng nhập từ 1 - 4 !!!")
