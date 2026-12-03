class Solution {
public:
    
    typedef struct zhan{
        char shuju[3500];
        int top;
    }zhan;
    void enzhan(zhan& s,char g)
    {
        if(s.top==3500) return;
       s.shuju[s.top]=g;
        s.top++;
    }
    void chuzhan(zhan& s)
    {
        if(s.top==0) return;
        s.top--;
    }
    char getz(zhan& s)
    {
        if(s.top==0) return 0;
        else
        {
           int n=s.top-1;
             return s.shuju[n];
        }
    }
    bool isValid(string s) {
        if(s.size()%2) return false;
        zhan k;
        k.top=0;
        int n=s.size();
        for(int i=0;i<n;i++)
        {
            if(getz(k)=='('&&s[i]==')'||getz(k)=='['&&s[i]==']'||getz(k)=='{'&&s[i]=='}')
                chuzhan(k);
            else
            enzhan(k,s[i]);
        }
        if(k.top==0)
        return 1;
        return 0;
    }
};