# مكتبة prices للغة APL

مكتبة prices للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prices`.

## التثبيت

```
عمار مكتبة تحميل prices
```

أو من داخل مشروعك:

```apl
استورد prices
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prices`، فلازم تكون متسطبة:

```
pip install prices
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 15، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريسيس_تاكس_فلات_تاكس` | `prices.tax.flat_tax` | دالة |
| `بريسيس_تاكسيد_موني_تاكسيد_موني` | `prices.taxed_money.TaxedMoney` | دالة |
| `بريسيس_تاكسيد_موني_تاكسيد_موني_كوانتيز` | `prices.taxed_money.TaxedMoney.quantize` | دالة |
| `بريسيس_تاكسيد_موني_مدى_تاكسيد_موني_مدى` | `prices.taxed_money_range.TaxedMoneyRange` | دالة |
| `بريسيس_تاكسيد_موني_مدى_تاكسيد_موني_مدى_ريبلاك` | `prices.taxed_money_range.TaxedMoneyRange.replace` | دالة |
| `بريسيس_تاكسيد_موني_مدى_تاكسيد_موني_مدى_كوانتيز` | `prices.taxed_money_range.TaxedMoneyRange.quantize` | دالة |
| `بريسيس_ديسكاونت_بيرسينتاج_ديسكاونت` | `prices.discount.percentage_discount` | دالة |
| `بريسيس_ديسكاونت_ثابت_ديسكاونت` | `prices.discount.fixed_discount` | دالة |
| `بريسيس_ديسكاونت_كسري_ديسكاونت` | `prices.discount.fractional_discount` | دالة |
| `بريسيس_موني_مدى_موني_مدى` | `prices.money_range.MoneyRange` | دالة |
| `بريسيس_موني_مدى_موني_مدى_ريبلاك` | `prices.money_range.MoneyRange.replace` | دالة |
| `بريسيس_موني_مدى_موني_مدى_كوانتيز` | `prices.money_range.MoneyRange.quantize` | دالة |
| `بريسيس_موني_موني` | `prices.money.Money` | دالة |
| `بريسيس_موني_موني_كوانتيز` | `prices.money.Money.quantize` | دالة |
| `بريسيس_وتيلس_مجموع` | `prices.utils.sum` | دالة |
| `بريسيس_ديسكاونت_ROUND_DOWN` | `prices.discount.ROUND_DOWN` | ثابت |
| `بريسيس_موني_ROUND_HALF_UP` | `prices.money.ROUND_HALF_UP` | ثابت |
