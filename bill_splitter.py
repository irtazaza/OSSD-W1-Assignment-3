#Exact bill splitting strictly using integer PKR (Pakistani Rupees).
#No floats, Decimals used as the system is based on PKR, and int data type solves the problem of division.

def split_bill_pkr(bill_pkr, tax_percent, tip_percent, num_people):

    # 1. Calculate tax rounded to nearest PKR
    tax_pkr = (bill_pkr * tax_percent + 50) // 100
    subtotal_pkr = bill_pkr + tax_pkr

    # 2. Calculate tip rounded to nearest PKR
    tip_pkr = (subtotal_pkr * tip_percent + 50) // 100
    total_pkr = subtotal_pkr + tip_pkr

    # 3. Whole PKR integer division & remainder
    base_share = total_pkr // num_people
    remainder = total_pkr % num_people

    # 4. Distribute leftover PKR 1 to 1 person
    shares = [
        base_share + (1 if i < remainder else 0)
        for i in range(num_people)
    ]
    
    return {
        "bill_pkr": bill_pkr,
        "tax_pkr": tax_pkr,
        "tip_pkr": tip_pkr,
        "total_pkr": total_pkr,
        "shares_pkr": shares,
        "exact_match": sum(shares) == total_pkr
    }


res = split_bill_pkr(1000, 16, 10, 3)
print(f"Total Bill: PKR {res['total_pkr']}")
print(f"Shares per Person: {res['shares_pkr']}")
print(f"Sum matches total exactly? {res['exact_match']}")
