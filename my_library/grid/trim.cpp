#include <bits/stdc++.h>
using namespace std;

#define rep(i, n) for (ll i = 0; i < (n); ++i)
#define repp(i, n) for (ll i = 1; i <= (n); ++i)
#define reps(i, m, n) for (ll i = (m); i <= (n); ++i)
typedef long long ll;
//グリッドのうち＃のある長方形を抜き取る関数

vector<string> trim(vector<string> a){
    ll h=a.size(),w=a[0].size();
    ll min_i=h,max_i=-1,min_j=w,max_j=-1;
    rep(i,h){
        rep(j,w){
            if(a[i][j]=='#'){
                min_i=min(min_i,i);
                min_j=min(min_j,j);
                max_i=max(max_i,i);
                max_j=max(max_j,j);
            }
        }
    }
    vector<string> b(max_i-min_i+1,string(max_j-min_j+1,'.'));
   rep(i,max_i-min_i+1){
    rep(j,max_j-min_j+1){
        b[i][j]=a[i+min_i][j+min_j];
    }
   }
   return b;
}