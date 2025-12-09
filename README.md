# 📂 Media Time Sorter (MTS)

A powerful Python desktop utility built with Tkinter for automatically organizing your digital media. MTS scans music, videos, and images from your specified input folders and copies or moves them to a designated output folder, sorting all files into subfolders based on their **modification year**.

**Built by:** Armin Ghajari

---

## ✨ Features

* **Year-Based Sorting:** Files are automatically placed into folders labeled by their modification year (e.g., `Output/videos/2025`).
* **Media Support:** Handles common extensions for Music (`.mp3`, `.flac`, etc.), Videos, and Images.
* **Copy & Cut Modes:** Supports both copying files (keeping originals) and cutting/moving files (deleting originals).
* **Progress Tracking:** Real-time progress bar and status updates during the transfer process.
* **Visual Summary:** Displays a pie chart overview of the total size distribution of files by type (Music, Videos, Images) before transfer.



---

## 🛠️ Installation & Usage

### Prerequisites

* **Python Version:** Python 3.8 is required if running from source code.
* **Dependencies:** The project relies on the libraries listed in `requirements.txt`.

### 🏃 How to Run the Application

#### 1. Running from the Standalone Executable (Recommended)

If you have downloaded the pre-built `StorageManager.exe` file:

1.  **Locate the File:** Find `StorageManager.exe` in the downloaded package (usually inside the `MAIN APP` folder).
2.  **Run Directly:** Simply double-click on `StorageManager.exe`. No Python installation is needed.
3.  Proceed to the **Step-by-Step Instructions** below.

#### 2. Running from Source Code

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YourUsername/Media-Time-Sorter.git](https://github.com/YourUsername/Media-Time-Sorter.git)
    cd Media-Time-Sorter
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Script:**
    ```bash
    python main.py
    ```

### 🖥️ Step-by-Step Instructions

1.  **Launch the App:** Open the `StorageManager.exe` or run `python main.py` to open the GUI.
2.  **Set Paths:** Use the **Browse** buttons to define the three essential paths:
    * **Music Path:** The source folder containing your music files.
    * **Videos and Photos Path:** The source folder containing your video and image files.
    * **Output Path:** The destination folder where the sorted files will be placed.
3.  **Wait for Scanning:** The app will automatically start scanning. The status label on the left will change to "Ready" once done.
4.  **View Summary:** The pie chart will update to visually summarize the total size of files found.
5.  **Perform Action:**
    * Click **COPY** to duplicate the files to the output path (safe archive).
    * Click **CUT** to move the files to the output path (frees up space on the source).
6.  **Progress:** The progress bar will track the transfer process. Once finished, the output folder will contain three subfolders (`music`, `videos`, `images`), each further sorted by year (e.g., `videos/2025`).

---

## 📦 Building the Executable (Optional)

If you wish to re-create the standalone executable (for developers):

1.  **Install PyInstaller:**
    ```bash
    pip install pyinstaller
    ```
2.  **Build with Icon:** (Assuming your icon file is named `icon.ico` and is in the main directory)
    ```bash
    pyinstaller --onefile --noconsole --name "StorageManager" --icon "icon.ico" main.py
    ```
3.  The executable will be available in the newly created `dist` folder.

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Feel free to fork the repository, submit issues, or contribute improvements!

***

### 🚩 نسخه فارسی (Farsi Version)

# 📂 ساماندهی فایل‌های رسانه‌ای بر اساس زمان (MTS)

یک ابزار دسکتاپ قدرتمند پایتون که با استفاده از Tkinter ساخته شده و برای سازماندهی خودکار فایل‌های رسانه‌ای دیجیتال شما طراحی شده است. MTS فایل‌های موزیک، ویدیو و تصویر را از پوشه‌های ورودی مشخص‌شده‌ی شما اسکن کرده و آن‌ها را به یک پوشه‌ی خروجی منتقل یا کپی می‌کند، در حالی که تمام فایل‌ها را بر اساس **سال آخرین تغییر** آن‌ها در زیرپوشه‌ها مرتب می‌کند.

**ساخته شده توسط:** آرمین قاجاری

---

## ✨ امکانات

* **مرتب‌سازی بر اساس سال:** فایل‌ها به طور خودکار در پوشه‌هایی که بر اساس سال تغییرشان نامگذاری شده‌اند قرار می‌گیرند (به عنوان مثال، `Output/videos/2025`).
* **پشتیبانی از رسانه:** پشتیبانی از پسوندهای رایج موزیک، ویدیو و تصویر.
* **حالت‌های کپی و کات:** پشتیبانی هم از کپی کردن فایل‌ها (نگه داشتن فایل اصلی) و هم از کات/منتقل کردن فایل‌ها (حذف فایل اصلی از منبع).
* **ردیابی پیشرفت:** نوار پیشرفت در زمان واقعی و به‌روزرسانی وضعیت در طول فرآیند انتقال.
* **خلاصه بصری:** نمایش نمودار دایره‌ای از توزیع حجم کل فایل‌ها بر اساس نوع (موزیک، ویدیو، تصویر) قبل از شروع انتقال.

---

## 🛠️ نصب و استفاده

### پیش‌نیازها

* **نسخه پایتون:** در صورت اجرای کد منبع، به پایتون نسخه 3.8 نیاز است.
* **وابستگی‌ها:** پروژه به کتابخانه‌های لیست شده در فایل `requirements.txt` وابسته است.

### 🏃 نحوه‌ی اجرای برنامه

#### ۱. اجرای مستقیم فایل اجرایی (EXE) (پیشنهادی)

اگر فایل اجرایی از پیش ساخته شده‌ی `StorageManager.exe` را دانلود کرده‌اید:

1.  **مکان‌یابی فایل:** فایل `StorageManager.exe` را در بسته دانلود شده (معمولاً داخل پوشه‌ی `MAIN APP`) پیدا کنید.
2.  **اجرای مستقیم:** به سادگی روی `StorageManager.exe` دابل کلیک کنید. نیازی به نصب پایتون نیست.
3.  به **دستورالعمل گام به گام** زیر مراجعه کنید.

#### ۲. اجرای کد منبع (Source Code)

1.  **کلون کردن مخزن (Repository):**
    ```bash
    git clone [https://github.com/YourUsername/Media-Time-Sorter.git](https://github.com/YourUsername/Media-Time-Sorter.git)
    cd Media-Time-Sorter
    ```

2.  **نصب وابستگی‌ها:**
    می‌توانید بسته‌های مورد نیاز را با استفاده از pip و فایل `requirements.txt` نصب کنید:
    ```bash
    pip install -r requirements.txt
    ```

3.  **اجرای اسکریپت:**
    ```bash
    python main.py
    ```

### 🖥️ دستورالعمل گام به گام

1.  **اجرای برنامه:** فایل `StorageManager.exe` را باز کرده یا دستور `python main.py` را اجرا کنید تا رابط کاربری گرافیکی (GUI) باز شود.
2.  **تنظیم مسیرها:** از دکمه‌های **Browse** برای تعریف سه مسیر ضروری استفاده کنید:
    * **Music Path:** پوشه‌ی منبع حاوی فایل‌های موزیک.
    * **Videos and Photos Path:** پوشه‌ی منبع حاوی فایل‌های ویدیو و تصویر.
    * **Output Path:** پوشه‌ی مقصد که فایل‌های مرتب شده در آن قرار خواهند گرفت.
3.  **انتظار برای اسکن:** برنامه به طور خودکار شروع به اسکن پوشه‌های ورودی می‌کند. برچسب وضعیت (Status) در سمت چپ پس از اتمام به "Ready" تغییر خواهد کرد.
4.  **مشاهده خلاصه:** نمودار دایره‌ای به‌روزرسانی می‌شود تا خلاصه‌ای بصری از حجم کل فایل‌های یافت شده را نشان دهد.
5.  **انجام عملیات:**
    * روی **COPY** کلیک کنید تا فایل‌ها به مسیر خروجی کپی شوند (بایگانی ایمن).
    * روی **CUT** کلیک کنید تا فایل‌ها به مسیر خروجی منتقل شوند (آزاد کردن فضا در منبع).
6.  **پیشرفت:** نوار پیشرفت فرآیند انتقال را ردیابی می‌کند. پس از اتمام، پوشه‌ی خروجی شامل سه زیرپوشه (`music`, `videos`, `images`) خواهد بود که هر کدام بر اساس سال مرتب شده‌اند (به عنوان مثال، `videos/2025`).

---

## 📜 لایسنس

این پروژه تحت لایسنس MIT منتشر شده است - برای جزئیات بیشتر به فایل [LICENSE](LICENSE) مراجعه کنید.

---

## 🤝 مشارکت

در فورک کردن مخزن، گزارش مشکلات (Issues) یا مشارکت در بهبود پروژه آزاد هستید!
