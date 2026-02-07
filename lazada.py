from flask import Flask, render_template 
    # Thư viện dùng để xây dựng web bằng python (Flask) 
    # render_template Đây là một hàm của Flask dùng để đọc file HTML (như index.html). Nó cho phép đổ dữ liệu từ Python vào giao diện web một cách tự động.

from selenium import webdriver
    # Selenium: Nó dùng để điều khiển trình duyệt tự động. Thay vì phải mở Chrome, gõ link, đợi web load, thì Selenium sẽ thay làm việc đó bằng code.
    # webdriver: Là thành phần trực tiếp ra lệnh cho trình duyệt (Chrome, Firefox,...) thực hiện các hành động như click, cuộn trang, hoặc lấy mã nguồn trang web.

from selenium.webdriver.common.by import By
    # By: Là một bộ lọc giúp định vị phần tử trên trang web.
    # Trang web được cấu tạo từ các thẻ HTML. Để lấy đúng tên sản phẩm hay giá tiền, dùng By để chỉ đường cho Selenium: "Hãy tìm cho tôi thẻ nào có CLASS_NAME là .RfADt" hoặc "thẻ nào có ID là ...".

from webdriver_manager.chrome import ChromeDriverManager
    # Selenium cần một file tên là chromedriver.exe trùng với phiên bản Chrome máy đang dùng. Nếu Chrome của tự động cập nhật, code sẽ lỗi. Thư viện này giúp tự động tải và cài đặt phiên bản phù hợp nhất

from selenium.webdriver.chrome.service import Service
    # Service: Dùng để khởi động và dừng "trình điều khiển" (driver). Nó là cầu nối trung gian để Python có thể nói chuyện được với trình duyệt Chrome thông qua file mà Webdriver Manager đã tải về.

import time

app = Flask(__name__) # Gọi hàm khởi tạo từ thư viện Flask (Thêm biến đặt biệt vào đây "__name__")

def get_lazada_data():
        options = webdriver.ChromeOptions() # đây là nơi cấu hình của chrome sẽ khởi chạy

        # options.add_argument("--headless") # Chạy ẩn danh nếu không muốn mở cửa sổ trình duyệt
        
        # Sửa lỗi đặt tên biến trùng với Class Service
        service_obj = Service(ChromeDriverManager().install()) 
        # Service: là chiếc cầu nối. ChromeDriverManager().install() giúp tự động tải về (driver) phù hợp với phiên bản Chrome trên máy .

        driver = webdriver.Chrome(service=service_obj, options=options)
        # driver: Đây là biến quan trọng nhất. Từ giây phút này, viết driver.lệnh_gì_đó, trình duyệt Chrome sẽ thực hiện y hệt như vậy.

        url = "https://www.lazada.vn/tag/b%C3%A0n-ph%C3%ADm-c%C6%A1/?q=b%C3%A0n%20ph%C3%ADm%20c%C6%A1&catalog_redirect_tag=true"
        driver.get(url)
        # Ở đây, đang yêu cầu nó tìm kiếm từ khóa "điện thoại" trên Lazada.

        print("Đang chờ Lazada tải trang...")
        time.sleep(10)

        # Lấy danh sách sản phẩm
        # QUAN TRỌNG: Phải dùng find_elements (có chữ 's') để lấy danh sách
        products = driver.find_elements(By.CSS_SELECTOR, ".Bm3ON")
        #find_elements: Tìm tất cả các phần tử khớp với yêu cầu và trả về một danh sách (list). Vì một trang tìm kiếm của Lazada có hàng chục sản phẩm, nên phải dùng số nhiều để không bỏ lỡ cái nào.
        # CSS Selector: rất mạnh trong việc tìm kiếm các thành phần trên web

        data = []
    
        for product in products[:10]: # giới hạn lấy 10 sản phẩm đầu
            try:
                title = product.find_element(By.CSS_SELECTOR, ".RfADt").text
                price = product.find_element(By.CSS_SELECTOR, ".ooOxS").text
                img = product.find_element(By.CSS_SELECTOR, "img").get_attribute("src")
                link = product.find_element(By.TAG_NAME, "a").get_attribute("href")

                data.append({
                    "title": title, 
                    "price": price, 
                    "img": img, 
                    "link": link
                })
            except Exception as e:
                print(f"Lỗi khi lấy SP: {e}")
                continue

        driver.quit()
        return data 

# @app.route("/")
#     # @ : Đây là một ký hiệu đặc biệt trong Python để gắn một chức năng vào một hàm.
#     # app.route: Báo cho Flask biết rằng đây là một địa chỉ URL.
#     # "/": Đây là đường dẫn gốc (Home)

# def home():
#         products_list = get_lazada_data() # Gọi hàm lấy dữ liệu từ lazada
#         return render_template("hoc.html", products=products_list) # gửi dữ liệu products sang HTML, HTML sẽ được phép dùng products

#     # Chạy web server
#     # Chạy Flask app nếu file được chạy trực tiếp 
# if __name__ == "__main__":
#         app.run(debug=True) # Debug =true giúp tự động reload khi code có thay 