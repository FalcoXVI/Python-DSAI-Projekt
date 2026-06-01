def brutto_calculation(lines):
    result = []
    for line in lines[1:]:
        productname = line[0]
        nettoprice = float(line[1])
        taxesPercentage = float(line[2])
        bruttoprice = nettoprice * (1 + taxesPercentage)
        bruttoprice = round(bruttoprice, 2)
        result.append([productname, nettoprice, taxesPercentage, bruttoprice])
    return result