"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng thú cưng chờ tắm của cửa hàng PetJoy.

Thú cưng đến trước được tắm trước. Mỗi phần tử trong hàng là mã thú cưng (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (thú cưng sắp được tắm)
        self.tail = None    # node cuối hàng (thú cưng vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
        node_moi = Node(value)
        if self.head is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi

        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("Hàng đợi rỗng")
        
        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size
    

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Thú cưng có mã thú cưng value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # PHA_2
        if self.head is None:
            return False

        # Trường hợp node đầu tiên cần xóa
        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1

            # Nếu hàng chỉ có một node
            if self.head is None:
                self.tail = None

            return True

        # Tìm node cần xóa
        current = self.head

        while current.next is not None:
            if current.next.value == value:
                node_xoa = current.next
                current.next = node_xoa.next
                self._size -= 1

                # Nếu xóa node cuối thì cập nhật tail
                if node_xoa == self.tail:
                    self.tail = current

                return True

            current = current.next

        return False