# Queue & Stack Lab

A bilingual Python teaching project that demonstrates two core data structures through small, observable simulations:

- **Queue (FIFO):** print jobs are processed in the order they arrive.
- **Stack (LIFO):** browser history moves back to the most recently opened page.

The application has a command-line interface and a Tkinter desktop interface. It does not print real files or make network requests.

## Learning outcomes

After working through the project, a student should be able to:

1. Explain FIFO and LIFO invariants and identify appropriate real-world use cases.
2. Implement queue operations with collections.deque and stack operations with a Python list.
3. Distinguish data structures from domain services and user interfaces.
4. Validate input, model expected failures with domain exceptions and preserve state after invalid operations.
5. Write tests for normal behavior, boundary conditions and command parsing.
6. Explain time complexity and the limits of a simulation.

## Project structure

    .
    ├── main.py                 CLI entry point
    ├── gui.py                  Tkinter desktop interface
    ├── queue_system.py         FIFO queue and print-job manager
    ├── stack_system.py         LIFO stack and browser-history manager
    ├── models.py               Immutable domain records
    ├── errors.py               Domain exceptions
    ├── utils/
    │   ├── parsing.py          Typed command parser with quoted arguments
    │   └── time.py             UTC timestamp helpers
    ├── tests/                  Unit and CLI tests
    ├── Docs/                   English and Persian reports
    ├── pyproject.toml          Pytest and Ruff configuration
    └── requirements-dev.txt    Pinned development tools

## Requirements

- Python 3.10 or newer.
- Tkinter for the desktop interface. On Debian/Ubuntu/Mint, install the matching system package if it is missing:

      sudo apt install python3-tk

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-dev.txt

On Windows PowerShell, activate the environment with:

    .venv\Scripts\Activate.ps1

## Run

Command-line interface:

    python main.py

Desktop interface:

    python gui.py

Example commands:

    PRINT "final project.pdf" 5
    PROCESS
    OPEN https://example.com "Course notes"
    BACK

The parser supports quoted filenames and multi-word page titles. Page URLs are stored as text; the simulation does not fetch them.

## Verify

    pytest
    ruff check .
    python -m compileall -q .

The GitHub Actions workflow runs the same checks on Python 3.11 through 3.14.

## Design notes

- Queue insertion and removal use deque append/popleft. Both are O(1).
- Stack insertion and removal use list append/pop. These operations are amortized O(1).
- Queue and stack snapshots are O(n), because they copy all stored items.
- Print timestamps are timezone-aware UTC values.
- Domain models reject empty names, non-positive page counts and naive timestamps.
- The parser converts text into typed command objects before the application dispatches behavior.
- The GUI reads state from the domain managers; it does not duplicate queue or history logic.

## Scope and limitations

This is an educational simulation, not a print spooler or a web browser. It has no persistence, real printer integration, URL fetching, forward navigation, multi-user access or background job processing. Those are possible extensions, not implemented features.

## فارسی

### معرفی

این پروژه یک آزمایشگاه کوچک پایتونی برای مشاهده دو ساختمان داده پایه است:

- **صف (FIFO):** درخواست‌های چاپ به ترتیب ورود پردازش می‌شوند.
- **پشته (LIFO):** بازگشت مرورگر به آخرین صفحه بازشده برمی‌گردد.

برنامه دو رابط خط فرمان و گرافیکی دارد. هیچ فایل واقعی چاپ نمی‌شود و هیچ درخواست شبکه‌ای ارسال نمی‌شود.

### اهداف یادگیری

- درک ناوردایی‌های FIFO و LIFO و انتخاب ساختار مناسب برای هر مسئله.
- پیاده‌سازی صف با collections.deque و پشته با list.
- جداسازی ساختمان داده، منطق دامنه و رابط کاربری.
- اعتبارسنجی ورودی و مدیریت خطاهای قابل انتظار.
- نوشتن آزمون برای رفتار عادی، ورودی نامعتبر و حالت‌های مرزی.
- توضیح پیچیدگی زمانی و محدودیت‌های شبیه‌سازی.

### اجرا

پیش‌نیاز: Python 3.10 یا جدیدتر. برای رابط گرافیکی، Tkinter نیز باید نصب باشد.

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-dev.txt
    python main.py

برای رابط گرافیکی:

    python gui.py

برای اجرای آزمون و بررسی کیفیت:

    pytest
    ruff check .

این پروژه صرفاً شبیه‌ساز آموزشی است؛ به چاپگر یا مرورگر واقعی متصل نمی‌شود.
