# 11-bob. Funksiya va Class shablonlari (Templates)

C++ dasturlash tilida **shablonlar (templates)** — bu bir xil mantiqiy algoritmni turli ma'lumot turlari bilan ishlatish imkonini beradigan kuchli mexanizmdir. Shablonlar yordamida dasturchi bir marta umumiy kod yozadi va kompilyator kerakli tiplarga moslashtirilgan nusxalarni avtomatik ravishda yaratib beradi. Shablonlar zamonaviy C++ ning eng muhim xususiyatlaridan biri bo'lib, STL (Standard Template Library) to'liq shablonlar asosida qurilgan.

---

## 1. Shablonlarga kirish

### 1.1. Muammo: nima uchun shablonlar kerak?

Dasturlash jarayonida ko'pincha bir xil mantiqiy amalni turli ma'lumot turlari uchun bajarish zaruriyati tug'iladi. Masalan, ikkita sonning kattasini topish funksiyasi `int`, `double`, `float` turlari uchun bir xil ishlaydi - faqat tur nomi farq qiladi.

Shablonlar bo'lmagan holatda dasturchi har bir tur uchun alohida funksiya yozishga majbur bo'ladi (Kodni takrorlash):

```cpp
// int uchun
int maksimal(int a, int b) { return (a > b) ? a : b; }

// double uchun
double maksimal(double a, double b) { return (a > b) ? a : b; }
```

Bu yondashuv **DRY (Don't Repeat Yourself)** tamoyiliga zid bo'lib, xatolik ehtimolini oshiradi va kengaytirishni qiyinlashtiradi.

### 1.2. Shablon tushunchasi va `template <typename T>` sintaksisi

Shablon yordamida dasturchi algoritmni **ma'lumot turidan mustaqil (type-independent)** holda bir marta yozadi.

```cpp
template <typename T>
T maksimal(T a, T b) {
    return (a > b) ? a : b;
}
```

Bu yerda:
*   `template` — kompilyatorga "bu shablon" ekanligini bildiruvchi kalit so'z.
*   `<typename T>` — `T` bu **tip parametri** (type parameter). U har qanday ma'lumot turini ifodalash uchun xizmat qiladigan "joy egallash belgisi" (placeholder) dir.

> **💡 Maslahat:**
> `typename` va `class` kalit so'zlari shablon parametri e'lonida **mutlaqo bir xil** ma'noni anglatadi. Zamonaviy uslubda `typename` ishlatish ko'proq tavsiya etiladi.

---

## 2. Funksiya shablonlari (Function Templates)

### 2.1. Funksiya shablonining ishlash mexanizmi

Funksiya shabloni — bu kompilyatorga berilgan "retsept" dir. Kompilyator dastur kodida shu shablon qaysi turlar bilan chaqirilganini tekshiradi va har bir tur uchun alohida funksiya nusxasini generatsiya qiladi. Bu jarayon **shablon instantsiyalash (template instantiation)** deb ataladi.

### 2.2. Birinchi misol: `swap`, `max`, `min` funksiyalari

```cpp
#include <iostream>
using namespace std;

template <typename T>
void almashtiruv(T &a, T &b) {
    T vaqtinchalik = a;
    a = b;
    b = vaqtinchalik;
}

int main() {
    int x = 5, y = 10;
    almashtiruv(x, y);  // T = int
    cout << "Keyin: x=" << x << ", y=" << y << endl;

    double d1 = 3.14, d2 = 2.71;
    almashtiruv(d1, d2); // T = double
    cout << "Kattasi: " << (d1 > d2 ? d1 : d2) << endl;

    return 0;
}
```

**🖥 Natija:**
```
Keyin: x=10, y=5
Kattasi: 3.14
```

### 2.3. Argument deduction — kompilyator T tipini qanday aniqlaydi?

Kompilyator funksiyaga berilgan argumentlar turidan `T` ning haqiqiy turini **avtomatik ravishda aniqlash** (Template Argument Deduction) qobiliyatiga ega.

> **⚠️ Diqqat:** Agar bir funksiyada ikki parametr bo'lsa va ularning turlari har xil bo'lsa (masalan, `int` va `double`), kompilyator `T` ni aniqlay olmay xato beradi. Bunday holda **aniq tip ko'rsatish** kerak: `qoshish<double>(5, 2.5)`.

### 2.4. Bir nechta shablon parametrlari

```cpp
template <typename T, typename U>
void chiqar(T birinchi, U ikkinchi) {
    cout << birinchi << " va " << ikkinchi << endl;
}
```

---

## 3. Class shablonlari (Class Templates)

Class shabloni kompilyatorga butun boshli sinfni (o'zgaruvchilar va metodlari bilan) umumlashtirishga imkon beradi.

### 3.1. Birinchi misol: `Quti<T>` — universal saqlash sinfi

```cpp
#include <iostream>
#include <string>
using namespace std;

template <typename T>
class Quti {
    T qiymat;
public:
    Quti(T q) : qiymat(q) {}
    T ochish() const { return qiymat; }
    void yangilash(T yangi) { qiymat = yangi; }
};

int main() {
    Quti<int> butunSonQuti(42);
    Quti<string> matnQuti("Salom Dunyo");

    cout << "Son: " << butunSonQuti.ochish() << endl;
    cout << "Matn: " << matnQuti.ochish() << endl;

    return 0;
}
```

### 3.2. Non-type (qiymat) shablon parametrlari

Shablon parametri faqat tip emas, balki aniq **qiymat** (konstanta) ham bo'lishi mumkin.

```cpp
template <typename T, int Hajm>
class StatikMassiv {
    T elementlar[Hajm]; 
    int joriy = 0;
public:
    void qoshish(T el) { if (joriy < Hajm) elementlar[joriy++] = el; }
};

// Ishlatilishi:
// StatikMassiv<int, 5> sonlar;
```

---

## 4. Shablonlarni ixtisoslashtirish (Template Specialization)

Ba'zan ma'lum bir tur uchun (masalan, `const char*` satrlari uchun) umumiy mantiq to'g'ri kelmasligi mumkin. Bunda **ixtisoslashtirilgan versiya** yoziladi.

```cpp
// Umumiy shablon
template <typename T>
class Printer {
public:
    static void chop(T v) { cout << "[Umumiy] " << v << endl; }
};

// bool uchun to'liq ixtisoslashtirish
template <>
class Printer<bool> {
public:
    static void chop(bool v) { cout << "[Bool] " << (v ? "TRUE" : "FALSE") << endl; }
};
```

---

## 5. Shablonlar bilan ishlashda muhim qoidalar

### 5.1. Shablonlar va header fayllar (.h)

> **⚠️ Muhim qoida:**
> Oddiy sinflardan farqli o'laroq, **shablon kodi to'liq header (.h) faylda yozilishi kerak.** Chunki kompilyator shablonni instantsiyalash uchun uning to'liq ta'rifini ko'rishi shart. Agar realizatsiyani `.cpp` faylda qoldirsangiz, linker xatosi (undefined reference) yuz beradi.

### 5.2. `static` a'zolar shablon klasslarda

Shablon sinfda `static` a'zo e'lon qilinsa, **har bir instantsiya (masalan, int va double) o'zining alohida static nusxasiga** ega bo'ladi.

---

## 6. STL (Standard Template Library)

**STL** — C++ standart kutubxonasining asosiy qismi bo'lib, u **to'liq shablonlar asosida** qurilgan.
*   **Konteynerlar:** `vector<T>`, `list<T>`, `map<K,V>`
*   **Algoritmlar:** `sort()`, `find()`, `count()`

---

## 7. Amaliy loyiha: `Stack<T>` (Universal Stek)

```cpp
#include <iostream>
#include <string>
using namespace std;

template <typename T, int MaxHajm = 100>
class Stack {
    T elementlar[MaxHajm];
    int tepa = -1;
public:
    bool boshmi() const { return tepa == -1; }
    void push(const T& el) { if (tepa < MaxHajm-1) elementlar[++tepa] = el; }
    void pop() { if (!boshmi()) tepa--; }
    T top() const { return boshmi() ? T() : elementlar[tepa]; }
};

int main() {
    Stack<int, 5> sonStek;
    sonStek.push(10); sonStek.push(20);
    cout << "Tepa: " << sonStek.top() << endl; // 20
    return 0;
}
```

---

## 8. Xulosa va tavsiyalar

### 8.1. Funksiya vs Class shablonlari

| Xususiyat | Funksiya shabloni | Class shabloni |
| :--- | :--- | :--- |
| **Maqsad** | Bitta funksiyani umumlashtirish | Butun sinfni umumlashtirish |
| **Tip aniqlash** | Avtomatik (Argument deduction) | Aniq ko'rsatish kerak (C++17 gacha) |
| **Ixtisoslashtirish**| To'liq ixtisoslash | Ham to'liq, ham qisman |

### 8.2. Mustaqil mashqlar
1.  **📝 Mashq (Oson):** `minimum` va `maximum` shablonlarini yozing.
2.  **📝 Mashq (O'rta):** `Massiv<T, N>` shablon sinfini yarating. Unda `qoshish()`, `hajm()` va `chiqar()` metodlari bo'lsin.
3.  **📝 Mashq (Murakkab):** `Dictionary<K, V>` shablon sinfini yarating (kalit-qiymat to'plami).
