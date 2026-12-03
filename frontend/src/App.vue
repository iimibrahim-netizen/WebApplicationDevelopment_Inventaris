<script setup>
import { ref, computed, onMounted } from 'vue'

import StatistikInventaris from './components/StatistikInventaris.vue'
import FormBarang from './components/FormBarang.vue'
import TabelBarang from './components/TabelBarang.vue'

// ==============================
// KONFIGURASI API
// ==============================
const API_URL = 'http://127.0.0.1:8000'

// ==============================
// STATE / DATA UTAMA
// ==============================
const barang = ref([])
const loading = ref(false)
const error = ref('')

// Pencarian dan sorting
const kataKunci = ref('')
const arahUrutan = ref('asc')

// ==============================
// GET DATA DARI FASTAPI
// ==============================
async function ambilBarang() {
  loading.value = true
  error.value = ''

  try {
    const response = await fetch(`${API_URL}/barang`)

    if (!response.ok) {
      throw new Error('Gagal mengambil data barang')
    }

    barang.value = await response.json()
  } catch (err) {
    console.error(err)
    error.value = 'Tidak dapat terhubung ke server FastAPI.'
  } finally {
    loading.value = false
  }
}

// ==============================
// STATISTIK COMPUTED
// ==============================

// Total jenis barang
const totalBarang = computed(() => {
  return barang.value.length
})

// Stok menipis + habis
// 0 = habis
// 1-5 = menipis
const stokKritis = computed(() => {
  return barang.value.filter((item) => {
    return item.jumlah_stok <= 5
  }).length
})

// Menghitung kategori unik
const jumlahKategori = computed(() => {
  const kategori = barang.value.map((item) => {
    return item.kategori
  })

  return new Set(kategori).size
})

// Menjumlahkan semua stok
const totalUnit = computed(() => {
  return barang.value.reduce((total, item) => {
    return total + item.jumlah_stok
  }, 0)
})

// ==============================
// PENCARIAN + SORTING
// ==============================
const barangTampil = computed(() => {
  const keyword = kataKunci.value
    .trim()
    .toLowerCase()

  // Filter berdasarkan:
// nama, kategori, atau lokasi gudang
  const hasilFilter = barang.value.filter((item) => {
    const nama = item.nama.toLowerCase()
    const kategori = item.kategori.toLowerCase()
    const lokasi = item.lokasi_gudang.toLowerCase()

    return (
      nama.includes(keyword) ||
      kategori.includes(keyword) ||
      lokasi.includes(keyword)
    )
  })

  // Copy array agar data asli tidak berubah
  const hasilUrut = [...hasilFilter]

  hasilUrut.sort((a, b) => {
    const hasil = a.nama.localeCompare(b.nama)

    if (arahUrutan.value === 'asc') {
      return hasil
    }

    return -hasil
  })

  return hasilUrut
})

// ==============================
// TOGGLE A-Z / Z-A
// ==============================
function ubahUrutan() {
  if (arahUrutan.value === 'asc') {
    arahUrutan.value = 'desc'
  } else {
    arahUrutan.value = 'asc'
  }
}

// ==============================
// DELETE BARANG
// ==============================
async function hapusBarang(id) {
  error.value = ''

  try {
    const response = await fetch(
      `${API_URL}/barang/${id}`,
      {
        method: 'DELETE'
      }
    )

    if (!response.ok) {
      throw new Error('Gagal menghapus barang')
    }

    // Refresh data setelah berhasil hapus
    await ambilBarang()

  } catch (err) {
    console.error(err)
    error.value = 'Barang gagal dihapus.'
  }
}
async function tambahBarang(barangBaru) {
  error.value = ''

  try {
    const response = await fetch(
      `${API_URL}/barang`,
      {
        method: 'POST',

        headers: {
          'Content-Type': 'application/json'
        },

        body: JSON.stringify(barangBaru)
      }
    )

    if (!response.ok) {
      throw new Error('Gagal menambahkan barang')
    }

    // Mengambil ulang data setelah POST berhasil
    await ambilBarang()

  } catch (err) {
    console.error(err)

    error.value =
      'Barang gagal ditambahkan.'
  }
}

// ==============================
// LOAD DATA KETIKA HALAMAN DIBUKA
// ==============================
onMounted(() => {
  ambilBarang()
})
</script>

<template>
  <main class="container">

    <!-- ==========================
         HEADER
    =========================== -->
    <header class="header">
      <div>
        <h1>Dashboard Inventaris</h1>
        <p>
          Kelola dan pantau stok barang gudang.
        </p>
      </div>
    </header>

    <!-- ==========================
         STATISTIK
    =========================== -->
    <StatistikInventaris
      :total-barang="totalBarang"
      :stok-kritis="stokKritis"
      :jumlah-kategori="jumlahKategori"
      :total-unit="totalUnit"
    />

    <!-- ==========================
         SEARCH + SORTING
    =========================== -->
    <section class="toolbar">

      <input
        v-model="kataKunci"
        type="text"
        class="input-cari"
        placeholder="Cari nama, kategori, atau lokasi..."
      />

      <button
        class="btn-sort"
        @click="ubahUrutan"
      >
        Urutkan:
        {{ arahUrutan === 'asc' ? 'A - Z' : 'Z - A' }}
      </button>

    </section>

    <!-- ==========================
         LOADING
    =========================== -->
    <div
      v-if="loading"
      class="status loading"
    >
      Memuat data inventaris...
    </div>

    <!-- ==========================
         ERROR
    =========================== -->
    <div
      v-else-if="error"
      class="status error"
    >
      <p>{{ error }}</p>

      <button
        class="btn-coba"
        @click="ambilBarang"
      >
        Coba Lagi
      </button>
    </div>

    <!-- ==========================
         DATA KOSONG
    =========================== -->
    <div
      v-else-if="barangTampil.length === 0"
      class="status kosong"
    >
      Tidak ada barang yang ditemukan.
    </div>

    <!-- ==========================
         TABEL BARANG
    =========================== -->
    <TabelBarang
      v-else
      :barang="barangTampil"
      @hapus="hapusBarang"
    />

  </main>
</template>

<style scoped>
.container {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 30px 20px;
  box-sizing: border-box;
}

/* ==========================
   HEADER
========================== */

.header {
  margin-bottom: 25px;
}

.header h1 {
  margin: 0 0 5px;
  color: #1e293b;
  font-size: 40px;
}

.header p {
  margin: 0;
  color: #64748b;
  font-size: 16px;
}

/* ==========================
   TOOLBAR
========================== */

.toolbar {
  display: flex;
  gap: 12px;
  margin-bottom: 20px;
}

.input-cari {
  flex: 1;
  padding: 12px 14px;

  border: 1px solid #cbd5e1;
  border-radius: 8px;

  font-size: 14px;

  box-sizing: border-box;
}

.input-cari:focus {
  outline: 2px solid #93c5fd;
  border-color: #2563eb;
}

.btn-sort {
  padding: 12px 18px;

  border: none;
  border-radius: 8px;

  background: #2563eb;
  color: white;

  font-size: 14px;
  cursor: pointer;

  transition: 0.2s;
}

.btn-sort:hover {
  background: #1d4ed8;
}

/* ==========================
   STATUS
========================== */

.status {
  margin-top: 20px;
  padding: 25px;

  text-align: center;
  border-radius: 8px;
}

.loading {
  background: #eff6ff;
  color: #1d4ed8;
}

.error {
  background: #fef2f2;
  color: #dc2626;
}

.error p {
  margin-top: 0;
}

.kosong {
  background: #f8fafc;
  color: #64748b;
}

.btn-coba {
  padding: 8px 15px;

  border: none;
  border-radius: 6px;

  background: #dc2626;
  color: white;

  cursor: pointer;
}

.btn-coba:hover {
  background: #b91c1c;
}

/* ==========================
   TABLET
========================== */

@media (max-width: 1023px) {

  .container {
    padding: 25px 16px;
  }

  .header h1 {
    font-size: 32px;
  }
}

/* ==========================
   MOBILE
========================== */

@media (max-width: 767px) {

  .container {
    padding: 20px 12px;
  }

  .header h1 {
    font-size: 27px;
  }

  .header p {
    font-size: 14px;
  }

  .toolbar {
    flex-direction: column;
  }

  .input-cari {
    width: 100%;
  }

  .btn-sort {
    width: 100%;
  }
}
</style>