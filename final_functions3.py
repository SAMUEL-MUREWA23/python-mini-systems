def cash_box_pmt_calc(amount_paid,total_amount_due):
    cash_box_calc = amount_paid - total_amount_due
    return cash_box_calc

def outstanding_payment_calc(Bang,amount_paid):
    outstanding_pmt_calc = (Bang - amount_paid)
    return outstanding_pmt_calc

def total_amount_due_calc (course_fee,reg_fee):
    total_amt_calc = (course_fee + reg_fee)
    return total_amt_calc

def calculate_reg_fee (course_fee):
    reg_fee_calc = 0.05 * course_fee
    return reg_fee_calc

student_name = input("Enter your name:")

try:
    no_course_selected = input("Enter number of courses selected:")
    course_fee = float(input("course fee:"))
    amount_paid = float(input("Amount paid:"))

except ValueError:
    print("opps!!,try using a better input")

else:
    reg_fee = calculate_reg_fee(course_fee)
    total_amount_due = total_amount_due_calc(course_fee,reg_fee)
    outstanding_payment = outstanding_payment_calc(total_amount_due,amount_paid)
    cash_box = cash_box_pmt_calc(amount_paid,total_amount_due)

    if outstanding_payment > 0:
        print("payment incomplete")
        print("outstanding payment:",outstanding_payment)

    elif outstanding_payment == 0:
        print("payment complete")

    elif outstanding_payment < 0:
        print("you have overpayed...")
        print("cash box:",cash_box)