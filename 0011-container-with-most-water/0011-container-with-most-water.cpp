class Solution {
public:
    int maxArea(vector<int>& height) {
        int n=height.size();
        int lp=0,rp=n-1,res=0,temp=0;
        while(lp<rp){
                temp=(rp-lp)*min(height[lp],height[rp]);
                res=max(temp,res);
                height[lp]<height[rp]?lp++:rp--;
        }
        return res;
    }
};