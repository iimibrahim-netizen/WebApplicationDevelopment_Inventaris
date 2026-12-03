<script setup>
defineProps({
  totalBarang: Number,
  stokKritis: Number,
  jumlahKategori: Number,
  totalUnit: Number
})
</script>

<template>
  <div class="statistik">
    <div class="kartu">
      <h3>Total Barang</h3>
      <p>{{ totalBarang }}</p>
    </div>

    <div class="kartu peringatan">
      <h3>Stok Menipis + Habis</h3>
      <p>{{ stokKritis }}</p>
    </div>

    <div class="kartu">
      <h3>Jumlah Kategori</h3>
      <p>{{ jumlahKategori }}</p>
    </div>

    <div class="kartu">
      <h3>Total Unit</h3>
      <p>{{ totalUnit }}</p>
    </div>
  </div>
</template>

<style scoped>
.statistik {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.kartu {
  background: white;
  padding: 20px;
  border-radius: 10px;
  border: 1px solid #ddd;
}

.kartu h3 {
  margin: 0 0 10px;
  font-size: 14px;
  color: #666;
}

.kartu p {
  margin: 0;
  font-size: 30px;
  font-weight: bold;
  color: #2563eb;
}

.peringatan p {
  color: #dc2626;
}

@media (max-width: 1023px) {
  .statistik {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 767px) {
  .statistik {
    grid-template-columns: 1fr;
  }
}
</style>