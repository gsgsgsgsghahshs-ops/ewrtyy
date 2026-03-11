# Instagram OSINT Tool
## اداه جمع معلومات انستغرام للبحث الامني

---

## ⚠️ تحذير مهم

**هذه الاداه للبحث الامني المعتمد فقط!**
- يجب ان يكون لديك اذن كتابي من انستغرام
- لا تستخدم هذه الاداه بدون اذن
- الاستخدام غير المشروع مرفوض تماماً

---

## 📋 المتطلبات

### متطلبات النظام
- نظام كالي لينكس (Kali Linux)
- بايثون 3.7 او اعلى

### المكتبات المطلوبة
```bash
pip install requests
```

---

## 🔧 التثبيت

### الخطوة 1: تنزيل الاداه
انسخ الاداه الى مسار العمل:
```bash
git clone https://github.com/yourrepo/instagram-osint.git
cd instagram-osint
```

### الخطوة 2: تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

---

## 🚀 طريقة الاستخدام

### الاستخدام الاساسي
```bash
python3 instagram_osint.py username
```

### مثال عملي
```bash
python3 instagram_osint.py example_user
```

### حفظ النتائج في ملف
```bash
python3 instagram_osint.py username --save
```

### تحديد اسم الملف الناتج
```bash
python3 instagram_osint.py username -o results.json
```

### وضع الصمت (اقل مخرجات)
```bash
python3 instagram_osint.py username -q
```

---

## 📖 اوامر مفيدة

| امر | الوصف |
|-----|-------|
| `python3 instagram_osint.py user --save` | جمع وحفظ البيانات |
| `python3 instagram_osint.py user -o data.json` | حفظ باسم محدد |
| `python3 instagram_osint.py user -q` | وضع الصمت |

---

## 📊 المخرجات

الاداه تجمع المعلومات التالية:

### معلومات الملف الشخصي
- اسم المستخدم
- الاسم الكامل
- الوصف (البايو)
- رابط خارجي

### الاحصائيات
- عدد المتابعين (Followers)
- عدد المتابعين له (Following)
- عدد المنشورات

### حالة الحساب
- هل الحساب خاص (Private)
- هل الحساب موثق (Verified)
- تصنيف العمل (Business)

### المنشورات الاخيرة
- صور المنشورات الاخيرة
- عدد الاعجابات
- التعليقات
- التاريخ

---

## ⚠️ حل المشاكل

### مشكلة: Rate Limit
```
[!] Rate limited. Try again later.
```
**الحل**: انتظر بضع دقائق وحاول مرة اخري

### مشكلة: User Not Found
```
[!] User not found
```
**الحل**: تأكد من صحة اسم المستخدم

### مشكلة: Connection Error
```
[!] Connection error
```
**الحل**: تحقق من اتصال الانترنيت

---

## 🔒 نصائح امنية

1. **استخدم VPN**: اخفي عنوان IP الخاص بك
2. **不要 استخدام الحسابات الشخصية**: استخدم حساب تجريبي للبحث
3. **وثق كل شيء**: احتفظ بسجلات البحث
4. **احترم الخصوصية**: لا تشارك البيانات المجمعة

---

## 📝 الترخيص

للاستخدام الشخصي والبحث الامني فقط!

---

## 👨‍💻 الكاتب

اداه بحث امني - For Security Research Only

