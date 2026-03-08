import requests
from django.shortcuts import render, redirect

# ==========================================
# CÁC HÀM CƠ BẢN (ĐĂNG NHẬP, ĐĂNG XUẤT, DASHBOARD)
# ==========================================

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Thử Đăng nhập là Khách hàng
        try:
            cust_res = requests.get('http://customer-service:8000/customers/')
            if cust_res.status_code == 200:
                for c in cust_res.json():
                    if c['email'] == email and c['password'] == password:
                        request.session['user_id'] = c['id']
                        request.session['user_name'] = c['name']
                        request.session['role'] = 'customer'
                        return redirect('customer_dashboard')
        except Exception as e: print("Customer login error:", e)

        # Thử Đăng nhập là Nhân viên
        try:
            staff_res = requests.get('http://staff-service:8000/staff/')
            if staff_res.status_code == 200:
                for s in staff_res.json():
                    if s['email'] == email and s['password'] == password:
                        request.session['user_id'] = s['id']
                        request.session['user_name'] = s['name']
                        request.session['role'] = 'staff'
                        return redirect('staff_dashboard')
        except Exception as e: print("Staff login error:", e)
        
        # Thử Đăng nhập là Quản lý
        try:
            mgr_res = requests.get('http://manager-service:8000/managers/')
            if mgr_res.status_code == 200:
                for m in mgr_res.json():
                    if m['email'] == email and m['password'] == password:
                        request.session['user_id'] = m['id']
                        request.session['user_name'] = m['name']
                        request.session['role'] = 'manager'
                        return redirect('manager_dashboard')
        except Exception as e: print("Manager login error:", e)

        return render(request, 'login.html', {'error': 'Sai email hoặc mật khẩu!'})
    return render(request, 'login.html')

def logout_view(request):
    request.session.flush()
    return redirect('login_view')

def customer_dashboard(request):
    if request.session.get('role') != 'customer': return redirect('login_view')
    books = []
    try:
        b_res = requests.get('http://book-service:8000/books/')
        if b_res.status_code == 200: books = b_res.json()
    except: pass
    return render(request, 'customer_dashboard.html', {'books': books, 'user_name': request.session.get('user_name')})

def staff_dashboard(request):
    if request.session.get('role') != 'staff': return redirect('login_view')
    books = []
    try:
        b_res = requests.get('http://book-service:8000/books/')
        if b_res.status_code == 200: books = b_res.json()
    except: pass
    return render(request, 'staff_dashboard.html', {'books': books, 'user_name': request.session.get('user_name')})

def manager_dashboard(request):
    if request.session.get('role') != 'manager': return redirect('login_view')
    return render(request, 'manager_dashboard.html', {'user_name': request.session.get('user_name')})

# ==========================================
# CÁC HÀM XỬ LÝ LUỒNG MUA SẮM & KHO HÀNG
# ==========================================

def view_cart(request):
    user_id = request.session.get('user_id')
    if not user_id: return redirect('login_view')
    cart_items = []
    try:
        response = requests.get("http://cart-service:8000/cart-items/")
        data = response.json()
        
        # Xử lý tự động bóc tách dữ liệu nếu DRF có bật phân trang (Pagination)
        all_items = data.get('results', data) if isinstance(data, dict) else data
        
        cart_items = [item for item in all_items if item['cart'] == user_id]
    except Exception as e: 
        print("Lỗi lấy dữ liệu Cart:", e)
        
    return render(request, 'cart.html', {'cart_items': cart_items})

def add_to_cart(request):
    if request.method == 'POST':
        user_id = request.session.get('user_id')
        book_id = request.POST.get('book_id')
        quantity = request.POST.get('quantity', 1)
        
        data = {"cart": user_id, "book_id": int(book_id), "quantity": int(quantity)}
        try:
            # HACK CHO MICROSERVICES: Thử tạo trước 1 giỏ hàng rỗng cho User này đề phòng DB bị xóa trắng
            requests.post("http://cart-service:8000/carts/", json={"id": user_id, "customer_id": user_id})
            
            # Sau khi chắc chắn đã có giỏ hàng, tiến hành nhét Item vào giỏ
            res = requests.post("http://cart-service:8000/cart-items/", json=data)
            print("--- LOG KẾT QUẢ THÊM GIỎ HÀNG ---")
            print("Status:", res.status_code)
            print("Chi tiết:", res.text)
            
        except Exception as e: 
            print("Lỗi kết nối đến Cart Service:", e)
            
    return redirect('view_cart')

def checkout_view(request):
    if not request.session.get('user_id'): return redirect('login_view')
    return render(request, 'checkout.html')

def place_order(request):
    if request.method == 'POST':
        user_id = request.session.get('user_id')
        address = request.POST.get('address')
        try:
            cart_resp = requests.get("http://cart-service:8000/cart-items/")
            cart_items = [item for item in cart_resp.json() if item['cart'] == user_id]
            order_items = [{"book_id": item['book_id'], "quantity": item['quantity'], "price": "50.00"} for item in cart_items]
            
            order_data = {"customer_id": user_id, "address": address, "items": order_items}
            requests.post("http://order-service:8000/orders/", json=order_data)
        except Exception as e: print("Lỗi đặt hàng:", e)
        return redirect('tracking_view')
    return redirect('view_cart')

def tracking_view(request):
    user_id = request.session.get('user_id')
    if not user_id: return redirect('login_view')
    orders = []
    try:
        resp = requests.get("http://order-service:8000/orders/")
        all_orders = resp.json()
        orders = [o for o in all_orders if o['customer_id'] == user_id]
    except Exception as e: print("Lỗi lấy đơn hàng:", e)
    return render(request, 'tracking.html', {'orders': orders})

def add_book_gateway(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        
        data = {
            "title": title,
            "author": author,
            "price": price,
            "stock": stock
        }
        
        try:
            requests.post("http://book-service:8000/books/", json=data)
        except Exception as e:
            print("Lỗi khi gửi sang Book Service:", e)
            
    return redirect('staff_dashboard')

def remove_from_cart(request, item_id):
    if not request.session.get('user_id'):
        return redirect('login_view')
    
    try:
        # Gửi lệnh DELETE sang Cart Service
        requests.delete(f"http://cart-service:8000/cart-items/{item_id}/")
    except Exception as e:
        print("Lỗi xóa khỏi giỏ:", e)
        
    return redirect('view_cart') # Xóa xong tải lại trang giỏ hàng

def book_detail(request, book_id):
    if not request.session.get('user_id'): return redirect('login_view')

    # 1. Lấy thông tin sách an toàn
    book = None
    try:
        b_res = requests.get('http://book-service:8000/books/')
        all_books = b_res.json()
        book = next((b for b in all_books if b['id'] == int(book_id)), None)
    except Exception as e: print("Lỗi lấy sách:", e)

    # 2. Lấy danh sách đánh giá
    reviews = []
    try:
        r_res = requests.get(f'http://comment-rate-service:8000/reviews/{book_id}/')
        print("--- KẾT QUẢ GET ĐÁNH GIÁ ---")
        print("Status:", r_res.status_code)
        print("Dữ liệu trả về:", r_res.text)
            
        if r_res.status_code == 200:
            reviews = r_res.json()
    except Exception as e: print("Lỗi lấy đánh giá:", e)
    return render(request, 'book_detail.html', {'book': book, 'reviews': reviews})

def submit_review(request):
    if request.method == 'POST':
        user_id = request.session.get('user_id')
        book_id = request.POST.get('book_id')
        rating = request.POST.get('rating')
        comment_text = request.POST.get('comment')

        data = {
            "book_id": int(book_id),
            "customer_id": user_id, 
            "rating": int(rating),
            "comment": comment_text # ĐÃ SỬA THÀNH CHỮ 'comment' CHO KHỚP VỚI DATABASE
        }
        try:
            requests.post("http://comment-rate-service:8000/reviews/", json=data)
        except Exception as e: print("Lỗi gửi đánh giá:", e)
        
        return redirect(f'/book/{book_id}/') 
    return redirect('customer_dashboard')