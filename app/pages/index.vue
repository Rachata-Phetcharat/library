<script setup lang="ts">
const { books, loading, addBook } = useBook();

// ตัวแปรสำหรับคุมฟอร์ม
const form = ref({ title: '', price: 0 });

// ฟังก์ชันเมื่อกดปุ่มบันทึก
const handleAdd = async () => {
    if (!form.value.title || form.value.price <= 0) return;
    await addBook({ ...form.value });
    form.value = { title: '', price: 0 }; // ล้างฟอร์มหลังจากเพิ่มเสร็จ
};

// ฟังก์ชันเมื่อกดลบ
// const handleDelete = async (id: number) => {
//     if (confirm("คุณแน่ใจนะว่าจะลบหนังสือเล่มนี้?")) {
//         await deleteBook(id);
//     }
// }

// const handleEdit = async (id: number, currentTitle: string, currentPrice: number) => {
//     // ตัวอย่าง: ใช้ prompt ง่ายๆ เพื่อรับค่าใหม่ (หรือจะใช้ฟอร์มแยกก็ได้)
//     const newTitle = prompt("แก้ไขชื่อหนังสือ:", currentTitle);
//     const newPrice = prompt("แก้ไขราคา:", currentPrice.toString());

//     if (newTitle !== null && newPrice !== null) {
//         await editBook(id, {
//             title: newTitle,
//             price: parseFloat(newPrice)
//         });
//     }
// };
</script>

<template>
    <div class="max-w-2xl mx-auto p-5 font-sans">
        <h2 class="text-2xl font-bold mb-6 flex items-center gap-2">
            <span>📖</span> จัดการคลังหนังสือ
        </h2>

        <div class="bg-gray-100 p-6 rounded-xl mb-8 shadow-sm">
            <h4 class="text-lg font-semibold mb-3">เพิ่มหนังสือใหม่</h4>
            <div class="flex flex-col sm:flex-row gap-3">
                <input v-model="form.title" placeholder="ชื่อหนังสือ"
                    class="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:outline-none" />
                <input v-model.number="form.price" type="number" placeholder="ราคา"
                    class="w-full sm:w-28 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:outline-none" />
                <UButton @click="handleAdd" :disabled="loading" color="success">
                    เพิ่ม
                </UButton>
            </div>
        </div>

        <div v-if="loading" class="text-center py-10 text-gray-500 animate-pulse">
            ⏳ กำลังประมวลผล...
        </div>

        <div v-else class="space-y-1">
            <div v-for="book in books" :key="book.id"
                class="flex flex-col sm:flex-row sm:items-center justify-between p-4 border-b border-gray-200 hover:bg-gray-50 transition-colors gap-4">
                <div class="flex gap-3 items-center">
                    <span class="text-gray-400 font-mono text-sm">#{{ book.id }}</span>
                    <span class="font-medium text-gray-800">{{ book.title }}</span>
                    <span class="text-blue-600 font-semibold">- {{ book.price }} บาท</span>
                </div>

                <div class="flex gap-2">
                    <EditBook :itemBook="{ id: book.id, title: book.title, price: book.price }" />
                    <DeleteBook :itemBook="{ id: book.id, title: book.title }" />
                </div>
            </div>
        </div>
    </div>
</template>
