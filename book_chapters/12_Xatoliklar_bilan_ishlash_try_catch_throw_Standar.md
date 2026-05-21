# 12-bob. Xatoliklar bilan ishlash. try, catch, throw.

C++ dasturlash tilida **xatoliklar bilan ishlash (exception handling)** — bu dastur ijrosi davomida kutilmagan holatlar yuzaga kelganida dasturning to'xtab qolishi yoki noto'g'ri natija berishining oldini olish uchun mo'ljallangan mexanizmdir. Bu mexanizm `try`, `catch` va `throw` kalit so'zlari orqali amalga oshiriladi.

---

## 1. Xatoliklar bilan ishlashga kirish

### 1.1. Muammo: dasturda xatoliklar nima uchun yuzaga keladi?

Xatoliklarning eng ko'p uchraydigan turlari:
*   **Foydalanuvchi xatoligi:** Noto'g'ri ma'lumot kiritish (masalan, yosh o'rniga harf kiritish).
*   **Mantiqiy xatolik:** Nolga bo'lish, massiv chegarasidan chiqish.
*   **Resurs xatoligi:** Fayl topilmasligi, xotira yetishmasligi.

### 1.2. Exception mexanizmi — zamonaviy yechim

C++ ning exception (istisno) mexanizmi uchta kalit so'zga asoslanadi:
*   **`throw`** — xatolik sodir bo'lganda istisno "otish" (tashlash).
*   **`try`** — xatolik yuzaga kelishi mumkin bo'lgan kodni "kuzatish".
*   **`catch`** — otilgan istisnoni "ushlash" va qayta ishlash.

> **💡 Eslatma:**
> Bu mexanizmning eng muhim afzalligi — **asosiy dastur mantiqini xatolarni qayta ishlash mantiqidan ajratib qo'yishi**dir.

---

## 2. `try`, `catch`, `throw` operatorlari

### 2.1. Asosiy sintaksis

```cpp
try {
    // Xato yuzaga kelishi mumkin bo'lgan kod
    if (xato_sharti) throw qiymat; 
}
catch (tur o'zgaruvchi) {
    // Istisnoni qayta ishlash
}
```

### 2.2. Birinchi to'liq amaliy misol

```cpp
#include <iostream>
#include <string>
using namespace std;

double xavfsizBolish(int a, int b) {
    if (b == 0) throw string("Xato: Nolga bo'lib bo'lmaydi!");
    return (double)a / b;
}

int main() {
    try {
        int x = 10, y = 0;
        cout << xavfsizBolish(x, y) << endl;
    }
    catch (const string &xabar) {
        cout << "[XATO] " << xabar << endl;
    }
    return 0;
}
```

**🖥 Natija:**
```
[XATO] Xato: Nolga bo'lib bo'lmaydi!
```

---

## 3. Exception mexanizmining chuqurroq jihatlari

### 3.1. Stack Unwinding (Stek bo'shatilishi)

Istisno otilganda, dastur `throw` nuqtasidan `catch` blokigacha bo'lgan barcha lokal o'zgaruvchilarning **destruktorlarini avtomatik chaqiradi**.

```cpp
class Resurs {
public:
    Resurs(string n) { cout << "Yaratildi: " << n << endl; }
    ~Resurs() { cout << "O'chirildi: " << n << endl; }
};
```

> **🏆 Oltin qoida:**
> Stack Unwinding resurslarning (xotira, fayllar) to'g'ri bo'shatilishini ta'minlaydi. Shu sababli, har doim **RAII** printsipiga amal qiling.

---

## 4. Standart xatolik turlari (`<stdexcept>`)

C++ standart kutubxonasi tayyor xatolik ierarxiyasini taqdim etadi:

*   **`std::logic_error`**: `invalid_argument`, `out_of_range`, `length_error`.
*   **`std::runtime_error`**: `overflow_error`, `underflow_error`.

### 4.1. Polimorf ushlash

Barcha standart istisnolar `std::exception` dan meros olgani uchun, ularni bitta `catch` bloki bilan ushlash mumkin:

```cpp
catch (const std::exception &e) {
    cout << "Xato: " << e.what() << endl;
}
```

---

## 5. Custom (maxsus) xatolik sinflari

O'z loyihangizga xos xatolik turlarini yaratish uchun `std::exception` dan meros olish tavsiya etiladi.

```cpp
#include <exception>

class BankXatosi : public std::exception {
    const char* what() const noexcept override {
        return "Bank amaliyotida xatolik: Balans yetarli emas!";
    }
};
```

---

## 6. Eng yaxshi amaliyotlar

1.  **`noexcept`**: Hech qanday istisno otmaydigan funksiyalarni `noexcept` bilan belgilang.
2.  **Referens bilan ushlash**: Istisnolarni doimo **const reference** (`const &`) bilan ushlang (**Object Slicing** muammosini oldini olish uchun).
3.  **Destruktorda throw**: Destruktor ichida hech qachon `throw` ishlatmang!

---

## 7. Xulosa va tavsiyalar

### 7.1. Qiyosiy jadval

| Xususiyat | Qaytarish kodlari (return) | Exception mexanizmi |
| :--- | :--- | :--- |
| **O'qilishi** | Past (har joyda if) | Yuqori (kod toza) |
| **Xavfsizlik** | Xatoni unutish oson | Ushlanmasa dastur to'xtaydi |
| **Konstruktor** | Ishlamaydi | Mukammal ishlaydi |

### 7.2. Mustaqil mashqlar
1.  **📝 Mashq (Oson):** Foydalanuvchi nolga bo'lishga urinsa `invalid_argument` otuvchi dastur yozing.
2.  **📝 Mashq (O'rta):** `Massiv` sinfida `operator[]` uchun `out_of_range` istisnosini qo'shing.
3.  **📝 Mashq (Qiyin):** Bank tizimi uchun `BalansYetarliEmas` maxsus xatolik sinfini yarating.
