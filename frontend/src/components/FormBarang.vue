<script setup>
import { ref } from 'vue'

// Event yang dikirim ke App.vue
const emit = defineEmits(['tambah'])

// Data form
const nama = ref('')
const kategori = ref('')
const jumlahStok = ref(0)
const lokasiGudang = ref('')

// Status form
const errorForm = ref('')
const sedangMengirim = ref(false)

// Reset semua input
function resetForm() {
  nama.value = ''
  kategori.value = ''
  jumlahStok.value = 0
  lokasiGudang.value = ''
  errorForm.value = ''
}

// Validasi dan kirim data
async function submitForm() {
  errorForm.value = ''

  // Bersihkan spasi
  const namaBersih = nama.value.trim()
  const kategoriBersih = kategori.value.trim()
  const lokasiBersih = lokasiGudang.value.trim()

  // Validasi input kosong
  if (
    !namaBersih ||
    !kategoriBersih ||
    !lokasiBersih
  ) {
    errorForm.value = 'Semua data barang wajib diisi.'
    return
  }

  // Validasi minimal karakter
  if (namaBersih.length < 2) {
    errorForm.value = 'Nama barang minimal 2 karakter.'
    return
  }

  if (kategoriBersih.length < 2) {
    errorForm.value = 'Kategori minimal 2 karakter.'
    return
  }

  if (lokasiBersih.length < 2) {
    errorForm.value = 'Lokasi gudang minimal 2 karakter.'
    return
  }

  // Validasi stok
  const stok = Number(jumlahStok.value)

  if (
    !Number.isInteger(stok) ||
    stok < 0
  ) {
    errorForm.value =
      'Jumlah stok harus berupa bilangan bulat 0 atau lebih.'
    return
  }

  // Membuat object sesuai Pydantic FastAPI
  const barangBaru = {
    nama: namaBersih,
    kategori: kategoriBersih,
    jumlah_stok: stok,
    lokasi_gudang: lokasiBersih
  }

  sedangMengirim.value = true

  try {
    /*
      App.vue menerima object ini.
      App.vue yang melakukan POST ke FastAPI.
    */
    emit('tambah', barangBaru)

    resetForm()

  } finally {
    sedangMengirim.value = false
  }
}
</script>

<template>
  <section class="form-container">

    <div class="form-header">
      <div>
        <h2>Tambah Barang</h2>

        <p>
          Tambahkan barang baru ke dalam inventaris.
        </p>
      </div>
    </div>

    <!-- Error validasi -->
    <div
      v-if="errorForm"
      class="form-error"
    >
      {{ errorForm }}
    </div>

    <!-- Form -->
    <form
      class="form-barang"
      @submit.prevent="submitForm"
    >

      <!-- Nama Barang -->
      <div class="form-group">
        <label for="nama">
          Nama Barang
        </label>

        <input
          id="nama"
          v-model="nama"
          type="text"
          placeholder="Contoh: Laptop Lenovo"
          autocomplete="off"
        />
      </div>

      <!-- Kategori -->
      <div class="form-group">
        <label for="kategori">
          Kategori
        </label>

        <input
          id="kategori"
          v-model="kategori"
          type="text"
          placeholder="Contoh: Elektronik"
          autocomplete="off"
        />
      </div>

      <!-- Jumlah Stok -->
      <div class="form-group">
        <label for="jumlah-stok">
          Jumlah Stok
        </label>

        <input
          id="jumlah-stok"
          v-model.number="jumlahStok"
          type="number"
          min="0"
          step="1"
          placeholder="0"
        />
      </div>

      <!-- Lokasi Gudang -->
      <div class="form-group">
        <label for="lokasi">
          Lokasi Gudang
        </label>

        <input
          id="lokasi"
          v-model="lokasiGudang"
          type="text"
          placeholder="Contoh: Gudang A"
          autocomplete="off"
        />
      </div>

      <!-- Tombol -->
      <div class="form-actions">

        <button
          type="button"
          class="btn-reset"
          :disabled="sedangMengirim"
          @click="resetForm"
        >
          Reset
        </button>

        <button
          type="submit"
          class="btn-tambah"
          :disabled="sedangMengirim"
        >
          {{
            sedangMengirim
              ? 'Menyimpan...'
              : '+ Tambah Barang'
          }}
        </button>

      </div>

    </form>

  </section>
</template>

<style scoped>
.form-container {
  margin-bottom: 24px;
  padding: 22px;

  background: white;

  border: 1px solid #e2e8f0;
  border-radius: 10px;

  box-sizing: border-box;
}

.form-header {
  margin-bottom: 20px;
}

.form-header h2 {
  margin: 0 0 5px;

  color: #1e293b;
  font-size: 20px;
}

.form-header p {
  margin: 0;

  color: #64748b;
  font-size: 14px;
}

/* ==========================
   FORM
========================== */

.form-barang {
  display: grid;

  grid-template-columns:
    2fr
    1.3fr
    0.8fr
    1.2fr;

  gap: 16px;

  align-items: end;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 7px;
}

.form-group label {
  color: #475569;

  font-size: 13px;
  font-weight: 600;
}

.form-group input {
  width: 100%;

  padding: 11px 12px;

  border: 1px solid #cbd5e1;
  border-radius: 7px;

  color: #1e293b;
  background: white;

  font-size: 14px;

  box-sizing: border-box;
}

.form-group input:focus {
  outline: 2px solid #bfdbfe;
  border-color: #2563eb;
}

.form-group input::placeholder {
  color: #94a3b8;
}

/* ==========================
   ERROR
========================== */

.form-error {
  margin-bottom: 16px;

  padding: 10px 12px;

  background: #fef2f2;

  border: 1px solid #fecaca;
  border-radius: 7px;

  color: #b91c1c;

  font-size: 13px;
}

/* ==========================
   BUTTON
========================== */

.form-actions {
  grid-column: 1 / -1;

  display: flex;

  justify-content: flex-end;

  gap: 10px;

  margin-top: 5px;
}

.btn-reset,
.btn-tambah {
  padding: 10px 17px;

  border: none;
  border-radius: 7px;

  font-size: 14px;
  font-weight: 600;

  cursor: pointer;
}

.btn-reset {
  border: 1px solid #cbd5e1;

  background: white;
  color: #475569;
}

.btn-reset:hover {
  background: #f8fafc;
}

.btn-tambah {
  background: #2563eb;
  color: white;
}

.btn-tambah:hover {
  background: #1d4ed8;
}

.btn-reset:disabled,
.btn-tambah:disabled {
  cursor: not-allowed;
  opacity: 0.6;
}

/* ==========================
   TABLET
========================== */

@media (max-width: 1023px) {

  .form-barang {
    grid-template-columns:
      repeat(2, 1fr);
  }

}

/* ==========================
   MOBILE
========================== */

@media (max-width: 767px) {

  .form-container {
    padding: 16px;
  }

  .form-barang {
    grid-template-columns: 1fr;
  }

  .form-actions {
    grid-column: auto;

    flex-direction: column-reverse;
  }

  .btn-reset,
  .btn-tambah {
    width: 100%;
  }

}
</style>