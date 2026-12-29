Last updated: 2026-12-07

# مكتبة libpci للغة APL

مكتبة libpci للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libpci`.

## التثبيت

```
عمار مكتبة تحميل libpci
```

أو من داخل مشروعك:

```apl
استورد libpci
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libpci`، فلازم تكون متسطبة:

```
pip install libpci
```

## الكلمات اللي بتضيفها

**6 عنصراً عربياً** (الدوال: 6، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبسي_غلاف_علم_بروبيرتي` | `libpci.wrapper.flag_property` | دالة |
| `ليبسي_غلاف_ليب_PCI` | `libpci.wrapper.LibPCI` | دالة |
| `ليبسي_غلاف_ليب_PCI_أغلق` | `libpci.wrapper.LibPCI.close` | دالة |
| `ليبسي_غلاف_ليب_PCI_لوكوب_ديفيك_اسم` | `libpci.wrapper.LibPCI.lookup_device_name` | دالة |
| `ليبسي_غلاف_ليب_PCI_لوكوب_سوبسيستيم_ديفيك_اسم` | `libpci.wrapper.LibPCI.lookup_subsystem_device_name` | دالة |
| `ليبسي_غلاف_ليب_PCI_لوكوب_فيندور_اسم` | `libpci.wrapper.LibPCI.lookup_vendor_name` | دالة |
