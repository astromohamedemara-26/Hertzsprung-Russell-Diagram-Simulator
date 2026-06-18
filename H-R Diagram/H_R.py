import numpy as np
import matplotlib.pyplot as plt

# ضبط حجم عينة النجوم الإجمالية
np.random.seed(42) # لتثبيت العشوائية والحصول على نفس الرسمة بدقة

# 1. محاكاة المجموعات النجمية الأربعة (الحرارة والإضاءة ومؤشر اللون)

# أ. التتابع الرئيسي (Main Sequence)
n_ms = 2000
T_ms = np.random.uniform(3000, 28000, n_ms)
# العلاقة الفيزيائية بين الإضاءة والحرارة للتتابع الرئيسي مع بعض التشتت الطبيعي
L_ms = (T_ms / 5800)**4.5 * np.random.uniform(0.1, 8, n_ms)
# حساب مؤشر اللون تقريبياً بناءً على الحرارة (علاقة عكسية لوغاريتمية)
BV_ms = 0.8 * (log_T_ms := np.log10(T_ms))**2 - 7.0 * log_T_ms + 15.0 

# ب. العمالقة الحمر (Red Giants)
n_giants = 400
T_giants = np.random.uniform(3000, 5000, n_giants)
L_giants = np.random.uniform(30, 800, n_giants)
BV_giants = np.random.uniform(1.0, 1.6, n_giants)

# ج. العمالقة الفائقة (Supergiants)
n_super = 80
T_super = np.random.uniform(3500, 25000, n_super)
L_super = np.random.uniform(20000, 500000, n_super)
BV_super = np.random.uniform(-0.3, 1.7, n_super)

# د. الأقزام البيضاء (White Dwarfs)
n_dwarfs = 250
T_dwarfs = np.random.uniform(8000, 25000, n_dwarfs)
L_dwarfs = np.random.uniform(0.0001, 0.01, n_dwarfs)
BV_dwarfs = np.random.uniform(-0.2, 0.4, n_dwarfs)

# دمج كل البيانات في مصفوفات موحدة للرسم
all_T = np.concatenate([T_ms, T_giants, T_super, T_dwarfs])
all_L = np.concatenate([L_ms, L_giants, L_super, L_dwarfs])
all_BV = np.concatenate([BV_ms, BV_giants, BV_super, BV_dwarfs])

# 2. بناء الرسم البياني الفلكي الاحترافي
fig, ax1 = plt.subplots(figsize=(11, 8))

# رسم النجوم وتلوينها باستخدام خريطة ألوان تحاكي ألوان النجوم الحقيقية (من الأزرق للأحمر)
scatter = ax1.scatter(all_T, all_L, c=all_BV, cmap='RdYlBu_r', s=4, alpha=0.8, vmin=-0.4, vmax=1.8)

# ضبط المحور الرأسي (الإضاءة) كمقياس لوغاريتمي
ax1.set_yscale('log')
ax1.set_ylim(1e-5, 1e6)

# ضبط وعكس المحور الأفقي الأول (درجة الحرارة - الساخن يساراً)
ax1.set_xlim(30000, 2500)
ax1.set_xlabel("Effective Temperature $T_{eff}$ (Kelvin)", fontsize=11, fontweight='bold')
ax1.set_ylabel(r"Luminosity ($L / L_{\odot}$)", fontsize=11, fontweight='bold')

# 3. إضافة المحور الأفقي الثاني في الأعلى لإظهار مؤشر اللون (B-V) والمجموعات الطيفية
ax2 = ax1.twiny()
ax2.set_xlim(ax1.get_xlim()) # مطابقة حدود المحور المعكوس

# تحديد مواقع الفئات الطيفية بناءً على درجات الحرارة المقابلة لها
spectral_ticks = [25000, 15000, 8500, 6700, 5500, 4200, 3200]
# كتابة الفئة الطيفية وأهم خط طيفي يميزها
spectral_labels = [
    'O\n(He II)', 
    'B\n(He I)', 
    'A\n(H Balmer)', 
    'F\n(Ca II)', 
    'G\n(Fe I / Solar)', 
    'K\n(CH Molecules)', 
    'M\n(TiO Bands)'
]

ax2.set_xticks(spectral_ticks)
ax2.set_xticklabels(spectral_labels, fontsize=9, fontweight='bold')
ax2.set_xlabel("Spectral Class & Dominant Spectral Lines", fontsize=11, color='darkblue', labelpad=10)

# 4. إضافة تسميات توضيحية للمجموعات داخل المخطط
ax1.text(6000, 2, "Main Sequence\n(Our Sun)", color='black', fontsize=9, weight='bold', style='italic')
ax1.text(3800, 200, "Red Giants", color='darkred', fontsize=10, weight='bold')
ax1.text(12000, 100000, "Supergiants", color='purple', fontsize=10, weight='bold')
ax1.text(18000, 0.0005, "White Dwarfs", color='darkblue', fontsize=10, weight='bold')

# إضافة شريط جانبي يوضح مؤشر اللون B-V
cbar = plt.colorbar(scatter, ax=ax1, pad=0.02)
cbar.set_label("Color Index (B - V)", fontsize=10, fontweight='bold')

plt.title("Detailed Hertzsprung-Russell (HR) Diagram Simulation", fontsize=14, fontweight='bold', pad=20)
ax1.grid(True, which="both", linestyle=':', alpha=0.5)

# حفظ وعرض النتيجة
plt.savefig("detailed_hr_diagram.png", dpi=300, bbox_inches='tight')
plt.show()