<script setup>
defineProps({
  barang: {
    type: Array,
    required: true
  }
})

const emit = defineEmits(['hapus'])

function statusStok(stok) {
  if (stok === 0) {
    return 'Habis'
  }

  if (stok <= 5) {
    return 'Menipis'
  }

  return 'Aman'
}

function kelasStatus(stok) {
  if (stok === 0) {
    return 'habis'
  }

  if (stok <= 5) {
    return 'menipis'
  }

  return 'aman'
}

function konfirmasiHapus(item) {
  const yakin = confirm(
    `Apakah Anda yakin ingin menghapus "${item.nama}"?`
  )

  if (yakin) {
    emit('hapus', item.id)
  }
}
</script>

<template>
  <div class="table-container">
    <table>

      <thead>
        <tr>
          <th>ID</th>
          <th>Nama Barang</th>
          <th>Kategori</th>
          <th>Stok</th>
          <th>Lokasi Gudang</th>
          <th>Status</th>
          <th>Aksi</th>
        </tr>
      </thead>

      <tbody>
        <tr
          v-for="item in barang"
          :key="item.id"
        >
          <td>
            {{ item.id }}
          </td>

          <td>
            <strong>
              {{ item.nama }}
            </strong>
          </td>

          <td>
            {{ item.kategori }}
          </td>

          <td>
            {{ item.jumlah_stok }}
          </td>

          <td>
            {{ item.lokasi_gudang }}
          </td>

          <td>
            <span
              class="badge"
              :class="kelasStatus(item.jumlah_stok)"
            >
              {{ statusStok(item.jumlah_stok) }}
            </span>
          </td>

          <td>
            <button
              type="button"
              class="btn-hapus"
              @click="konfirmasiHapus(item)"
            >
              Hapus
            </button>
          </td>

        </tr>
      </tbody>

    </table>
  </div>
</template>

<style scoped>
.table-container {
  width: 100%;
  overflow-x: auto;

  border: 1px solid #e2e8f0;
  border-radius: 10px;

  background: white;
}

table {
  width: 100%;
  min-width: 850px;

  border-collapse: collapse;

  background: white;
}

th,
td {
  padding: 14px;

  text-align: left;

  border-bottom: 1px solid #e2e8f0;
}

th {
  background: #f8fafc;

  color: #475569;

  font-size: 14px;
  font-weight: 700;
}

td {
  color: #64748b;

  font-size: 14px;
}

td strong {
  color: #334155;
}

tbody tr:hover {
  background: #f8fafc;
}

tbody tr:last-child td {
  border-bottom: none;
}

/* =========================
   STATUS BADGE
========================= */

.badge {
  display: inline-block;

  padding: 6px 12px;

  border-radius: 20px;

  font-size: 12px;
  font-weight: 700;
}

/* Stok > 5 */

.aman {
  background: #dcfce7;
  color: #166534;
}

/* Stok 1 - 5 */

.menipis {
  background: #fef3c7;
  color: #92400e;
}

/* Stok = 0 */

.habis {
  background: #fee2e2;
  color: #991b1b;
}

/* =========================
   TOMBOL HAPUS
========================= */

.btn-hapus {
  padding: 7px 12px;

  border: none;
  border-radius: 6px;

  background: #dc2626;
  color: white;

  font-size: 13px;
  font-weight: 600;

  cursor: pointer;

  transition: background 0.2s;
}

.btn-hapus:hover {
  background: #b91c1c;
}

.btn-hapus:active {
  background: #991b1b;
}

/* =========================
   TABLET
========================= */

@media (max-width: 1023px) {
  th,
  td {
    padding: 12px;
  }
}

/* =========================
   MOBILE
========================= */

@media (max-width: 767px) {
  .table-container {
    border-radius: 8px;
  }

  th,
  td {
    padding: 10px;

    font-size: 13px;
  }

  .badge {
    padding: 5px 9px;

    font-size: 11px;
  }

  .btn-hapus {
    padding: 6px 10px;

    font-size: 12px;
  }
}
</style>