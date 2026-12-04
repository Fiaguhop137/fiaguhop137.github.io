#include <string>
#include <iostream>
std::string invert(const std::string& abba){
    std::string baab="";
    for(char i:abba){baab+=i^1;};
    return baab;
};
int main(){
    std::string abba="0";
    std::cout<<abba;
    while(true){
        std::string baab=invert(abba);
        std::cout<<baab<<std::flush;
        abba+=baab;
    };
};
