Magic Christmas Tree 3D - Computer Vision Project
Dự án Magic Christmas Tree 3D là một ứng dụng tương tác thời gian thực kết hợp giữa Thị giác máy tính (Computer Vision) và Đồ họa máy tính (Computer Graphics). Ứng dụng cho phép người dùng điều khiển một cây thông Noel được tạo bởi hàng ngàn hạt sáng lấp lánh thông qua cử chỉ tay từ Camera.
 Tính năng nổi bật
Điều khiển cử chỉ (Gesture Control): Sử dụng thư viện Mediapipe để nhận diện và theo dõi khớp bàn tay với độ chính xác cao.
Hiệu ứng hạt 3D (3D Particle System): Cây thông được cấu tạo từ 1200+ hạt sáng với hiệu ứng chiều sâu (Z-axis depth), tạo cảm giác không gian 3D thực thụ.
Tương tác thời gian thực:
Nắm tay (Fist): Các hạt sáng tự động gom lại, hình thành cây thông Noel lung linh.
Xòe tay (Open Palm): Kích hoạt hiệu ứng "Explosion", các hạt sao tỏa ra khắp màn hình.
Hình trái tim (Heart Gesture): Nhận diện khi hai đầu ngón trỏ chạm nhau để vẽ một trái tim toán học (Procedural Heart) rực rỡ.
Theo dõi vị trí: Cây thông trượt theo vị trí cổ tay người dùng một cách mượt mà.
Giao diện trực quan: Tích hợp cửa sổ xem trước camera và bảng hướng dẫn ngay trên màn hình ứng dụng.
 Công nghệ sử dụng
Ngôn ngữ: Python 3.12+
Thư viện chính:
OpenCV: Xử lý luồng video từ webcam và lật ảnh gương.
MediaPipe: Framework của Google dùng để nhận diện các điểm mốc (landmarks) trên bàn tay.
Pygame: Công cụ xử lý đồ họa, chuyển động hạt và giao diện người dùng (UI).
Math: Sử dụng các thuật toán hình học để vẽ trái tim và tính toán quỹ đạo hạt.
 Hướng dẫn cài đặt
Yêu cầu hệ thống: Đã cài đặt Python 3.12 hoặc mới hơn.
Cài đặt thư viện:
Bash
pip install opencv-python mediapipe pygame
Chạy ứng dụng:
Bash
python christmas_magic.py
 Cách sử dụng
Bước 1: Đưa tay lên trước Camera (khoảng cách 0.5m - 1m).
Bước 2: Di chuyển cổ tay để dời vị trí cây thông.
Bước 3: Nắm tay để thấy cây thông xuất hiện; xòe tay để tạo hiệu ứng pháo hoa sao.
Bước 4: Dùng hai tay tạo hình trái tim (chạm 2 đầu ngón trỏ) để kích hoạt thông điệp yêu thương.
Tác giả
Ming Wang
Dự án được phát triển với mục đích học tập và giải trí trong mùa Giáng sinh 2025.
