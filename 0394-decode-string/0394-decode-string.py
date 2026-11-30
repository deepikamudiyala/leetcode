class Solution:
    def decodeString(self, s: str) -> str:
        st=[]
        for ch in s:
            if ch!=']':
                st.append(ch)
            else:
                cstr=""
                while st[-1]!='[':
                    cstr=st.pop()+cstr
                st.pop()
                num=""
                while st and st[-1].isdigit():
                    num=st.pop()+num
                cstr=int(num)*cstr
                st.append(cstr)
        return "".join(st)