# Lịch Tour de France 2027

Tour de France lần thứ 114 diễn ra từ **02 đến 25/07/2027**, xuất phát ở **Edinburgh** và về đích tại **Paris Champs-Élysées**. Lịch gồm **21 chặng và 3 ngày nghỉ**. Ban tổ chức công bố tổng cự ly **3.479 km** trước khi phê chuẩn.

## Đăng ký lịch

- [Xem lịch và lọc chặng](https://bidikid77-hub.github.io/tourdefrance2027/)
- [Địa chỉ HTTPS của lịch ICS](https://bidikid77-hub.github.io/tourdefrance2027/tour-de-france-2027.ics)
- Apple Calendar / iPhone có thể đăng ký qua nút **Mở Apple Calendar** trên trang hoặc địa chỉ WebCal dưới đây.

```text
webcal://bidikid77-hub.github.io/tourdefrance2027/tour-de-france-2027.ics
```

Các sự kiện ở dạng cả ngày. Mỗi chặng có điểm đi và đến, cự ly, loại đường, tổng độ cao leo và liên kết bình đồ chính thức. Kết quả sẽ được bổ sung khi ASO đăng bảng xếp hạng đúng mùa giải. Đăng ký bằng URL để nhận bản cập nhật theo chu kỳ của ứng dụng lịch.

## Lộ trình

| Ngày | Chặng | Lộ trình | Cự ly | Loại |
| --- | --- | --- | ---: | --- |
| 02/07 | [1](https://www.letour.fr/en/stage-1) | Edinburgh → Carlisle | 185 km | Đường bằng |
| 03/07 | [2](https://www.letour.fr/en/stage-2) | Keswick → Liverpool | 223 km | Đường đồi |
| 04/07 | [3](https://www.letour.fr/en/stage-3) | Welshpool → Cardiff | 223 km | Đường đồi |
| 05/07 | Nghỉ | Cherbourg-en-Cotentin | — | Ngày nghỉ |
| 06/07 | [4](https://www.letour.fr/en/stage-4) | Cherbourg-en-Cotentin → Cherbourg-en-Cotentin | 171 km | Đường đồi |
| 07/07 | [5](https://www.letour.fr/en/stage-5) | Pontorson → Plumelec | 178 km | Đường đồi |
| 08/07 | [6](https://www.letour.fr/en/stage-6) | Vannes → Angers | 193 km | Đường đồi |
| 09/07 | [7](https://www.letour.fr/en/stage-7) | Blois → Chambord | 38 km | Tính giờ cá nhân |
| 10/07 | [8](https://www.letour.fr/en/stage-8) | Bourges → Le Creusot | 224 km | Đường đồi |
| 11/07 | [9](https://www.letour.fr/en/stage-9) | Villars-les-Dombes Parc des Oiseaux → Grand Colombier | 162 km | Leo núi |
| 12/07 | Nghỉ | Haute-Savoie | — | Ngày nghỉ |
| 13/07 | [10](https://www.letour.fr/en/stage-10) | Annecy → Sallanches | 171 km | Leo núi |
| 14/07 | [11](https://www.letour.fr/en/stage-11) | Cluses → Les Saisies | 150 km | Leo núi |
| 15/07 | [12](https://www.letour.fr/en/stage-12) | Chambéry → Valence | 162 km | Đường bằng |
| 16/07 | [13](https://www.letour.fr/en/stage-13) | Aubenas → Montpellier | 164 km | Đường bằng |
| 17/07 | [14](https://www.letour.fr/en/stage-14) | Montpellier → Mende | 199 km | Leo núi |
| 18/07 | [15](https://www.letour.fr/en/stage-15) | Rodez → Albi | 169 km | Đường đồi |
| 19/07 | Nghỉ | Toulouse | — | Ngày nghỉ |
| 20/07 | [16](https://www.letour.fr/en/stage-16) | Toulouse → Toulouse | 33 km | Tính giờ cá nhân |
| 21/07 | [17](https://www.letour.fr/en/stage-17) | Muret → Pau | 186 km | Đường bằng |
| 22/07 | [18](https://www.letour.fr/en/stage-18) | Pau → Saint-Lary-Soulan Col du Portet | 174 km | Leo núi |
| 23/07 | [19](https://www.letour.fr/en/stage-19) | Hasparren → Laruns | 160 km | Leo núi |
| 24/07 | [20](https://www.letour.fr/en/stage-20) | Maubourguet → Libourne | 198 km | Đường bằng |
| 25/07 | [21](https://www.letour.fr/en/stage-21) | Saint-Quentin-en-Yvelines → Paris Champs-Élysées | 116 km | Đường bằng |

[Trang lộ trình chính thức của ASO](https://www.letour.fr/en/parcours-general) · [Bản đồ ASO (PDF)](https://storage-aso.lequipe.fr/ASO/cycling_tdf/tdf27-aff-400x600-parcours-uk.pdf)

Loại chặng theo bảng chi tiết của ASO. Bảng này liệt kê 6 chặng đường bằng và 7 chặng đường đồi, trong khi phần tổng quan của ASO ghi 7 và 6.

## Bảo trì

Cập nhật dữ liệu trong `tour-de-france-2027.json`, chạy `python3 generate_ics.py` và commit cả JSON lẫn ICS. Dùng `python3 generate_ics.py --check` để kiểm tra hai tệp khớp nhau. Có thể xem thử tại máy bằng `python3 -m http.server 8000`.

GitHub Actions kiểm tra lịch ở pull request và triển khai GitHub Pages từ nhánh `main`. Trong thời gian cập nhật tháng 7/2027, workflow kiểm tra kết quả mỗi ngày lúc 23:59 (giờ Việt Nam) và ghi kết quả mới vào JSON và ICS. Có thể chạy lại từ tab **Actions** với lựa chọn **Fetch results again for all stages already raced**. Trước giải, workflow tạo một commit rỗng vào ngày đầu tháng để duy trì lịch chạy trên repo công khai.
