# TLU Lab - Selenium automation tests

Bộ kiểm thử giao diện web độc lập cho ứng dụng `tlu-lab`, dùng Python, pytest
và Selenium WebDriver. Các bài kiểm thử demo chỉ đọc dữ liệu. Kiểm thử đăng nhập
cần tài khoản qua biến môi trường; kiểm thử đặt lịch trực tiếp sẽ gửi yêu cầu
bằng tài khoản thành viên rồi dùng tài khoản cán bộ từ chối yêu cầu để mở lại ca.

## Yêu cầu

- Python 3.10 trở lên
- Google Chrome hoặc Microsoft Edge (Chromium)
- Ứng dụng `tlu-lab` đang chạy

Selenium Manager sẽ tự tìm hoặc tải WebDriver phù hợp khi chạy lần đầu.

## Cài đặt

Mở terminal tại thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Khởi động ứng dụng trong một terminal khác:

```powershell
cd ..\tlu-lab
pnpm dev
```

## Chạy kiểm thử

Từ thư mục `tlu-lab-selenium`:

```powershell
python -m pytest
```

Mặc định Selenium truy cập website Render và hiển thị trình duyệt. Sau mỗi test,
trình duyệt chờ 5 giây rồi tự đóng. Chọn Edge bằng `SELENIUM_BROWSER`; có thể
tăng thời gian chờ bằng `SELENIUM_HOLD_SECONDS`:

```powershell
$env:SELENIUM_BROWSER = "edge"
$env:SELENIUM_HEADLESS = "0"
$env:SELENIUM_HOLD_SECONDS = "10"
python -m pytest
```

Đặt `SELENIUM_BROWSER` thành `chrome` để dùng Chrome. Đặt
`TLU_LAB_BASE_URL` để chạy với một địa chỉ khác, chẳng hạn ứng dụng local:

```powershell
$env:TLU_LAB_BASE_URL = "http://localhost:3000"
python -m pytest
```

Đặt `SELENIUM_HEADLESS` thành `1` để chạy ẩn; khi đó thời gian chờ mặc định là
0 giây. `SELENIUM_HOLD_SECONDS` là thời gian giữ cửa sổ sau mỗi test, tính bằng
giây.

## Kiểm thử tài khoản và đặt lịch

Nhập thông tin hai tài khoản vào biến môi trường của PowerShell hiện tại; không
lưu mật khẩu vào mã nguồn hoặc commit vào repository:

```powershell
$env:TLU_LAB_MEMBER_EMAIL = Read-Host "Email tài khoản thành viên"
$env:TLU_LAB_ADMIN_EMAIL = Read-Host "Email tài khoản cán bộ"
function Set-SecretEnvironmentVariable($Name, $Prompt) {
    $secure = Read-Host $Prompt -AsSecureString
    $pointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    try {
        [Environment]::SetEnvironmentVariable(
            $Name,
            [Runtime.InteropServices.Marshal]::PtrToStringBSTR($pointer),
            "Process"
        )
    } finally {
        [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($pointer)
    }
}
Set-SecretEnvironmentVariable "TLU_LAB_MEMBER_PASSWORD" "Mật khẩu tài khoản thành viên"
Set-SecretEnvironmentVariable "TLU_LAB_ADMIN_PASSWORD" "Mật khẩu tài khoản cán bộ"
```

Chạy kiểm thử đăng nhập và kiểm tra trang quản trị:

```powershell
python -m pytest tests/test_authenticated.py -k "sign_in or admin_console"
```

Kiểm thử đặt lịch có tạo một yêu cầu thật, sau đó đăng nhập bằng tài khoản cán bộ
để từ chối yêu cầu và giải phóng ca. Bản ghi từ chối vẫn được lưu trong lịch sử.
Chỉ bật khi muốn thực hiện luồng này:

```powershell
$env:TLU_LAB_ENABLE_BOOKING_TESTS = "1"
python -m pytest tests/test_authenticated.py::test_member_can_book_and_admin_can_reject
```

Để chạy riêng một nhóm kiểm thử:

```powershell
python -m pytest tests/test_demo.py
python -m pytest tests/test_login.py
```
