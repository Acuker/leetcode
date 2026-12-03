class Solution {
    public int maxArea(int[] height) {
        int i=0,j=height.length-1;
        
        int max=Math.min(height[i],height[j])*(j);
        while(i!=j){
            if(height[i]>height[j]){
                max=Math.max(max,height[j]*(j-i));
                j--;
            }else{
                max=Math.max(max,height[i]*(j-i));
                i++;
            }
          
        }
        return max;
    }
}