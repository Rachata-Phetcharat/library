<script setup lang="ts">
// ดึงฟังก์ชัน editBook และสถานะ loading มาจาก Composable
const { deleteBook, loading } = useBook();

const props = defineProps<{
    itemBook: {
        id: number,
        title: string
    }
}>();

// ฟังก์ชันส่งการแก้ไข
const isOpen = ref(false); // สำหรับคุมการปิด Modal หลังเซฟ (ถ้า UModal รองรับ)

const handleDelete = async () => {
    await deleteBook(props.itemBook.id)
    // ปิด Modal หรือแจ้งเตือนตามต้องการ
    isOpen.value = false;
};
</script>

<template>
    <UModal v-model:open="isOpen" title="ลบหนังสือ">
        <UButton
            class="px-3 py-1 text-sm bg-red-50 text-red-600 border border-red-200 rounded hover:bg-red-100 transition-colors">
            🗑️ ลบ
        </UButton>

        <template #body>
            <div class="">
                <div class="space-y-4">
                    <div>
                        <label class="block text-sm font-medium mb-1">ลบหนังสือ</label>
                        <label class="block text-sm font-medium mb-1">ต้องการลบหนังสือ <span
                                class="text-red-600 font-semibold">{{ props.itemBook.title
                                }}</span> ใช่หรือไม่</label>
                    </div>
                    <div class="flex justify-end gap-2 mt-4">
                        <UButton color="neutral" variant="ghost" @click="isOpen = false">ยกเลิก</UButton>
                        <UButton type="submit" :loading="loading" color="error" @click="handleDelete">ลบ</UButton>
                    </div>
                </div>
            </div>
        </template>
    </UModal>
</template>