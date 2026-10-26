class Solution {
public:
    int repeatedNTimes(vector<int>& nums) {
        int temp;
        std::sort(nums.begin(), nums.end());
        for(int i = 0; i + 1 < nums.size();  i++){
            if(nums[i] == nums[i+1]){
                temp = nums[i];
            }
        }
        return temp;
    }
};