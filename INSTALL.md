# 📥 دليل التثبيت والتشغيل (Installation Guide)

هذا الدليل يشرح كيفية تثبيت وتشغيل أداة **Noxa** على جميع الأنظمة المدعومة (Windows, Linux, Android/Termux).

> **ملاحظة:** تأكد من تثبيت `Python` و `Git` على جهازك قبل البدء.

---

## 1. التثبيت على نظام Windows 🪟

1. **تحميل الأداة:**
   افتح موجه الأوامر (CMD) أو PowerShell واكتب الأمر التالي:
   ```cmd
   git clone https://github.com/NOXDEVPLOER/NOXA.git
   ```


2. **الدخول للمجلد:**
   ```cmd
   cd NOXA
   ```

3. **التثبيت التلقائي:**
   شغل ملف التثبيت:
   ```cmd
   INSTALL.bat
   ```
   *أو يمكنك تثبيت المكتبات يدوياً:*
   ```cmd
   pip install -r source/requirements.txt
   ```

4. **تشغيل الأداة:**
   ```cmd
   python source/main.py
   ```

---

## 2. التثبيت على نظام Linux 🐧 
*(Ubuntu, Kali Linux, Debian, etc.)*

1. **تحميل الأداة:**
   ```bash
   git clone https://github.com/NOXDEVPLOER/NOXA.git
   cd NOXA
   ```

2. **منح الصلاحيات والتثبيت:**
   اجعل ملف التثبيت قابلاً للتنفيذ ثم شغله:
   ```bash
   chmod +x INSTALL.sh
   sudo ./INSTALL.sh
   ```

3. **تشغيل الأداة:**
   ```bash
   python3 source/main.py
   ```

---

## 3. التثبيت على نظام Android (Termux) 🤖

إذا كنت تستخدم تطبيق **Termux**، اتبع الخطوات التالية بدقة:

1. **تحديث الحزم الأساسية وتثبيت Git و Python:**
   ```bash
   pkg update && pkg upgrade -y
   pkg install git python -y
   ```

2. **تحميل الأداة:**
   ```bash
   git clone https://github.com/NOXDEVPLOER/NOXA.git
   ```

2. **الدخول للمجلد:**
   ```bash
   cd NOXA
   ```

3. **التثبيت (مهم جداً):**
   استخدم السكريبت المخصص لـ Termux لتثبيت جميع المكتبات والأدوات اللازمة:
   ```bash
   chmod +x INSTALL_TERMUX.sh
   ./INSTALL_TERMUX.sh
   ```

4. **تشغيل الأداة:**
   ```bash
   python source/main.py
   ```

---

## 🛠️ حل المشاكل الشائعة

- **مشكلة `ModuleNotFoundError`:**
  تأكد من أنك قمت بتثبيت المتطلبات (`requirements.txt`) بشكل صحيح.
  
- **مشكلة في تثبيت `cryptography` على Termux:**
  تأكد من تشغيل `INSTALL_TERMUX.sh` لأنه يحتوي على إعدادات خاصة لبناء هذه المكتبة على أندرويد.

- **الأداة لا تعمل؟**
  تأكد من أنك تستخدم إصدار Python 3.8 أو أحدث.
