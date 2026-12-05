class Solution:
    def decryptMessage(self, s: str) -> str:
        code=s.split()
        ans=''
        for x in range(len(code)):
            c=code[x]
            decrypted=''
            i=c.find('#')
            encrypt=c[:i]
            slide=int(c[i+1:])
            for j in encrypt:
                idx=(ord(j)-ord('a'))
                decrypted+=chr(ord('a')+(idx-slide)%26)
            ans+=decrypted
            if x!=len(code)-1:
                ans+=' '
        return ans