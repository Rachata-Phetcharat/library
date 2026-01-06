<script setup lang="ts">
// ดึงฟังก์ชัน editBook และสถานะ loading มาจาก Composable
const { editBook, loading } = useBook();

const props = defineProps<{
    itemBook: {
        id: number,
        title: string,
        price: number
    }
}>();

// สร้างตัวแปรภายในสำหรับแก้ในฟอร์ม โดยก๊อปปี้ค่ามาจาก props
const editForm = ref({
    title: props.itemBook.title,
    price: props.itemBook.price
});

// ฟังก์ชันส่งการแก้ไข
const isOpen = ref(false); // สำหรับคุมการปิด Modal หลังเซฟ (ถ้า UModal รองรับ)

const handleUpdate = async () => {
    if (!editForm.value.title || editForm.value.price <= 0) return;

    await editBook(props.itemBook.id, {
        title: editForm.value.title,
        price: editForm.value.price
    });

    // ปิด Modal หรือแจ้งเตือนตามต้องการ
    isOpen.value = false;
};
</script>

<template>
    <UModal v-model:open="isOpen" title="แก้ไขข้อมูลหนังสือ">
        <UButton @click="isOpen = true"
            class="px-3 py-1 text-sm bg-amber-50 text-amber-600 border border-amber-200 rounded hover:bg-amber-100 transition-colors">
            ✏️ แก้ไข
        </UButton>

        <template #body>
            <div class="">
                <form @submit.prevent="handleUpdate">
                    <div class="space-y-4">
                        <div>
                            <label class="block text-sm font-medium mb-1">ชื่อหนังสือ</label>
                            <UInput v-model="editForm.title" class="w-full" />
                        </div>
                        <div>
                            <label class="block text-sm font-medium mb-1">ราคา</label>
                            <UInput v-model.number="editForm.price" type="number" class="w-full" />
                        </div>
                        <div class="flex justify-end gap-2 mt-4">
                            <UButton color="neutral" variant="ghost" @click="isOpen = false">ยกเลิก</UButton>
                            <UButton type="submit" :loading="loading" color="primary">อัปเดต</UButton>
                        </div>
                    </div>
                </form>
            </div>
        </template>
    </UModal>
</template>