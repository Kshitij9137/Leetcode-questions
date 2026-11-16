class Solution {
public:

    int sumOfSquare(int num){
        int result = 0;
        int temp;
        while(num>0){
            temp = num %10;
            result += temp*temp;
            num = num/10;
        }
        return result;
    }

    bool isHappy(int n) {
        unordered_set<int> seen;
        while (n != 1) {
            n = sumOfSquare(n);
            if (seen.find(n) != seen.end()) {
                return false; // cycle detected
            }
            seen.insert(n);
        }
        return true;

    }
};