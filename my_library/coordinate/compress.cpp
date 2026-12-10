#include <bits/stdc++.h>
using namespace std;

#define rep(i, n) for (ll i = 0; i < (n); ++i)
#define repp(i, n) for (ll i = 1; i <= (n); ++i)
#define reps(i, m, n) for (ll i = (m); i <= (n); ++i)
typedef long long ll;

vector<ll> compress(vector<ll> a){
    ll n=a.size();
    map<ll,ll> mp;
   rep(i,n)mp[a[i]]=0;
   ll id=1;
   for(auto& p:mp)p.second=id++;
   rep(i,n)a[i]=mp[a[i]];
   return a;
}