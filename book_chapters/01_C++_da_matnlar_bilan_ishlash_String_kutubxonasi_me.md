# 1-bob. C++ da matnlar bilan ishlash. String kutubxonasi metodlari.

## Satrlarga kirish

Dasturlashda matnli ma'lumotlar (ismlar, manzillar, xabarlar) bilan ishlash eng ko'p uchraydigan vazifalardan biridir. C++ tilida buni amalga oshirishning ikkita asosiy yo‘li bor.

### 1.1. C-style string va C++ `std::string`

C++ tili C tilining davomchisi bo‘lgani uchun, unda hali ham eski uslubdagi matnlar ishlatiladi. Lekin zamonaviy dasturlashda `std::string` klassi mutloq yetakchidir.

*   **C-style string:** Bu shunchaki belgilar massivi (`char` array). Uning oxiri har doim maxfiy `\0` (null-terminator) belgisi bilan tugaydi.
    *   *Kamchiligi:* Hajmi chegaralangan, xotira bilan ishlash xavfli, matnlarni qo‘shish yoki solishtirish uchun qo‘shimcha funksiyalar (`strcpy`, `strlen`) kerak.

*   **C++ `std::string`:** Bu maxsus klass bo‘lib, u massivni o‘z ichiga oladi, lekin uni boshqarishni to‘liq avtomatlashtiradi.
    *   *Afzalligi:* Hajmi dinamik ravishda o‘zgaradi, xavfsiz va juda ko‘p tayyor metodlarga ega.

> **💡 Sehrli sumka qiyosi:**
> **C-style string** — bu qo‘lda yasalgan oddiy qog‘oz quti. Agar unga sig‘maydigan narsa solmoqchi bo‘lsangiz, quti yirtilib ketadi (Buffer Overflow).  
> **std::string** — bu "sehrli" sumka. Ichiga qancha narsa solsangiz, u o‘zi shuncha kengayaveradi.

### 1.2. Nega `std::string` ni tanlashimiz kerak?

| Xususiyat | C-style String (char[]) | C++ std::string |
| :--- | :--- | :--- |
| **Turi** | Belgilar massivi | Klass (Obyekt) |
| **Hajmi** | Statik (Oldindan belgilangan) | Dinamik (O'zi o'zgaradi) |
| **Birlashtirish** | `strcat()` funksiyasi kerak | Shunchaki `+` operatori |
| **Xavfsizlik** | Past (Xato qilish oson) | Yuqori (Avtomatlashgan) |

### 1.3. Kutubxonani ulash va ishni boshlash

C++ da matnlar bilan ishlash uchun `#include <string>` sarlavha faylini ulashimiz shart.

**Eng oddiy namuna:**

```cpp
#include <iostream>
#include <string> // Satrlar bilan ishlash kutubxonasi

using namespace std;

int main() {
    string salom = "Assalomu alaykum";
    string ism = "Aziz";
    
    // Matnlarni birlashtirish (Concatenation)
    string natija = salom + ", " + ism + "!";
    
    cout << natija << endl; 
    return 0;
}
```

**🖥 Natija:**
`Assalomu alaykum, Aziz!`

---

## 2. Satrlarni yaratish va kiritish-chiqarish

### 2.1. Satrlarni yaratish (Initsializatsiya)

```cpp
string s1;              // Bo‘sh satr
string s2 = "Salom";    // Qiymat bilan
string s3("Dunyo");     // Konstruktor orqali
string s4 = s2;         // Nusxa olish
string s5(5, 'A');      // Takrorlanuvchi belgilar: "AAAAA"
```

### 2.2. Kiritish va chiqarish (Input/Output)

**A) `cin >>` operatori:** Satrni faqat birinchi bo‘shliqqa (probel) gacha o‘qiydi.
```cpp
string ism;
cout << "Ismingizni kiriting: ";
cin >> ism; // "Ali Valiyev" kiritilsa, faqat "Ali" o'qiladi.
```

**B) `getline()` funksiyasi:** Butun bir gapni (probellari bilan) o‘qib olish uchun.
```cpp
string toliqIsm;
cout << "To'liq ismingizni kiriting: ";
getline(cin, toliqIsm); // "Ali Valiyev" - hammasini o'qiydi.
```

> **⚠️ Muhim maslahat:** Agar siz `cin >>` dan keyin darrov `getline()` ishlatmoqchi bo‘lsangiz, oraliqda `cin.ignore();` funksiyasini chaqirib qo‘yishingiz shart. Aks holda, `getline()` oldingi kiritishdan qolgan "Enter" belgisini o‘qib oladi.

---

## 3. O‘lcham va Sig‘im (Capacity) metodlari

*   **`size()` / `length()`**: Satrdagi belgilar sonini qaytaradi.
*   **`empty()`**: Satr bo'sh bo'lsa `true` qaytaradi.
*   **`clear()`**: Satr ichidagi barcha belgilarni o'chirib tashlaydi.
*   **`capacity()`**: Satrga xotiradan hozircha ajratilgan umumiy joy.

```cpp
string s = "C++";
cout << "Uzunligi: " << s.size() << endl;      // 3
s.clear();
if (s.empty()) cout << "Satr bo'sh!" << endl;
```

---

## 4. Elementlarga murojaat (Access)

*   **`s[i]`**: Indeks orqali murojaat (tezkor, lekin xavfsizligi past).
*   **`s.at(i)`**: Indeks orqali murojaat (xavfsiz, chegaradan chiqsa xato beradi).
*   **`front()` / `back()`**: Birinchi va oxirgi harfga murojaat.

```cpp
string s = "Dastur";
cout << s[0];      // 'D'
cout << s.at(1);   // 'a'
s.back() = '!';    // "Dastur!"
```

---

## 5. Satrni tahrirlash (Modifiers)

*   **`push_back('A')`**: Oxiriga bitta belgi qo'shish.
*   **`append("matn")`**: Matn qo'shish.
*   **`insert(index, "matn")`**: Ko'rsatilgan joyga matn qistirish.
*   **`erase(index, len)`**: Ma'lum bir qismni o'chirish.
*   **`replace(index, len, "yangi")`**: Bir qismni boshqasiga almashtirish.

```cpp
string s = "Salom";
s.push_back('!');            // "Salom!"
s.insert(0, "Assalom, ");     // "Assalom, Salom!"
s.erase(8, 6);               // "Assalom, !"
```

---

## 6. Qidiruv va Kesib olish (Operations)

*   **`find("soz")`**: So'zning birinchi uchragan indeksini qaytaradi. Topilmasa `string::npos` qaytaradi.
*   **`substr(index, len)`**: Matndan nusxa kesib oladi.

```cpp
string email = "ali.valiyev@university.uz";
size_t joy = email.find('@');
if (joy != string::npos) {
    string login = email.substr(0, joy); // "ali.valiyev"
}
```

---

## 7. Taqqoslash va Konvertatsiya (Conversion)

*   **`compare(s2)`**: Ikki matnni solishtiradi (0 bo'lsa - teng).
*   **`to_string(son)`**: Sonni matnga aylantiradi.
*   **`stoi(matn)`**: Matnni butun songa (`int`) aylantiradi.

```cpp
int yosh = 20;
string s = "Men " + to_string(yosh) + " yoshdaman";

string narx_m = "150";
int narx = stoi(narx_m); // 150
```
