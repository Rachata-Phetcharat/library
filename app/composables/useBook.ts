interface Book {
  id: number;
  title: string;
  price: number;
}

export const useBook = () => {
  const config = useRuntimeConfig();
  const apiBase = `${config.public.apiBase}/book/`;

  // ดึงข้อมูล (Read)
  const { data: books, pending: loading, refresh } = useFetch<Book[]>(apiBase);

  // เพิ่มข้อมูล (Create)
  const addBook = async (payload: { title: string; price: number }) => {
    try {
      await $fetch(apiBase, {
        method: "POST",
        body: payload,
      });
      await refresh(); // สั่งให้ useFetch ดึงข้อมูลใหม่ทันทีหลังจากเพิ่มสำเร็จ
    } catch (e) {
      console.error("Add error:", e);
      alert("ไม่สามารถเพิ่มหนังสือได้");
    }
  };

  // ลบข้อมูล (Delete)
  const deleteBook = async (id: number) => {
    try {
      await $fetch(`${apiBase}${id}`, {
        method: "DELETE",
      });
      await refresh(); // สั่งให้ดึงข้อมูลใหม่ หน้าจอจะหายไป 1 แถวทันที
    } catch (e) {
      console.error("Delete error:", e);
    }
  };

  const editBook = async (
    id: number,
    payload: { title: string; price: number }
  ) => {
    try {
      await $fetch(`${apiBase}${id}`, {
        method: "PUT",
        body: payload, // ส่งแค่ title และ price ไปใน body
      });
      await refresh();
    } catch (e) {
      console.error("Edit error:", e);
      alert("แก้ไขข้อมูลไม่สำเร็จ");
    }
  };

  return { books, loading, refresh, addBook, deleteBook, editBook };
};
