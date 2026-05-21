# 14-bob. Assotsiativ konteynerlar: std::map, std::set, std::pair.

C++ standart kutubxonasida **assotsiativ konteynerlar** — bu ma'lumotlarni **kalit (key)** asosida tartiblab saqlaydigan va juda tez qidirish imkonini beradigan ma'lumotlar tuzilmalaridir. Ketma-ket konteynerlardan (`vector`, `list`) farqli o'laroq, assotsiativ konteynerlarda elementlar qo'shilish tartibida emas, balki **kalit bo'yicha avtomatik tartiblangan** holda saqlanadi.

---

## 1. Assotsiativ konteynerlarga kirish

### 1.1. Ketma-ket va assotsiativ konteynerlar farqi

Ketma-ket konteynerlarda elementlar **dasturchi qo'shgan tartibda** saqlanadi. Assotsiativ konteynerlarda esa elementlar **kalit qiymati bo'yicha avtomatik tartiblanadi**.

Buni hayotiy misolga o'xshatish mumkin: ketma-ket konteyner — bu kitoblarni javonga qo'ygan tartibda saqlaydigan javon. Assotsiativ konteyner esa — kutubxona katalogi: kitoblar muallif ismi yoki mavzu bo'yicha avtomatik tartiblanadi.

### 1.2. Assotsiativ konteynerlar tasnifi

| Guruh | Konteynerlar | Ichki tuzilishi |
| :--- | :--- | :--- |
| **Tartiblangan (Ordered)** | `set`, `map`, `multiset`, `multimap` | **Red-Black Tree** (O(log n)) |
| **Tartiblanmagan (Unordered)** | `unordered_set`, `unordered_map` | **Hash Table** (O(1) o'rtacha) |

---

## 2. `std::pair` — Juftlik tuzilmasi

`std::pair` — bu ikki xil turdagi qiymatni bitta obyektda saqlash uchun mo'ljallangan qurilish blokidir.

```cpp
#include <iostream>
#include <utility>
#include <string>

int main() {
    std::pair<std::string, int> talaba("Ali", 20);
    std::cout << talaba.first << " yoshi: " << talaba.second << std::endl;
    return 0;
}
```

---

## 3. `std::set` — Noyob elementlar to'plami

`std::set` elementlarni **tartiblangan va takrorlanmas** holda saqlaydi.

```cpp
#include <iostream>
#include <set>
#include <string>

int main() {
    std::set<std::string> kurslar = {"Fizika", "Matematika", "Dasturlash", "Fizika"};
    
    // "Fizika" faqat bir marta saqlanadi va alifbo tartibida chiqadi
    for (const auto& k : kurslar) {
        std::cout << " - " << k << std::endl;
    }
    return 0;
}
```

**🖥 Natija:**
```
 - Dasturlash
 - Fizika
 - Matematika
```

---

## 4. `std::map` — Kalit-qiymat lug'ati

`std::map` ma'lumotlarni **kalit-qiymat juftliklari** sifatida saqlaydi. Kalitlar noyob bo'lishi shart.

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, std::string> telefonlar;
    telefonlar["Ali"] = "+998901234567";
    telefonlar["Vali"] = "+998907654321";

    std::cout << "Ali ning raqami: " << telefonlar["Ali"] << std::endl;
    return 0;
}
```

> **⚠️ Muhim qoida:**
> `map`da `operator[]` kalit mavjud bo'lmasa, **yangi element yaratadi** va unga default qiymat beradi. Faqat tekshirish uchun `find()` yoki `count()` metodlaridan foydalaning.

---

## 5. Qidiruv va Saralash algoritmlari

### 5.1. `std::sort()`
Faqat **Random Access Iterator** ni qo'llab-quvvatlaydigan konteynerlar (`vector`, `deque`) uchun ishlaydi. Vaqt murakkabligi: **O(n log n)**.

### 5.2. `std::binary_search()`
Faqat **tartiblangan** konteynerlarda ishlaydi. Vaqt murakkabligi: **O(log n)**.

### 5.3. Konteynerning o'z `find()` metodi
`set` va `map` da qidirish uchun doimo ularning o'z `find()` metodidan foydalaning (O(log n)), chunki u umumiy `std::find()` (O(n)) dan ancha tezroq.

---

## 6. Amaliy loyiha — Telefon daftarchasi

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, std::string> daftar;
    
    daftar["Politsiya"] = "102";
    daftar["Tez yordam"] = "103";
    daftar["Yong'in xavfsizligi"] = "101";

    std::cout << "=== Shoshilinch raqamlar ===" << std::endl;
    for (const auto& [nomi, raqam] : daftar) {
        std::cout << nomi << ": " << raqam << std::endl;
    }
    
    return 0;
}
```

**🖥 Natija:**
```
=== Shoshilinch raqamlar ===
Politsiya: 102
Tez yordam: 103
Yong'in xavfsizligi: 101
```

---

## 7. Xulosa va topshiriqlar

1.  **📝 Mashq (Oson):** `std::set<int>` yarating, unga takroriy sonlar qo'shing va noyob elementlar sonini chiqaring.
2.  **📝 Mashq (O'rta):** `std::map<string, int>` yordamida lug'at yarating va elementlarni kalit bo'yicha qidiring.
3.  **📝 Mashq (Qiyin):** Matndagi so'zlarning uchrash sonini hisoblovchi dastur yozing.
