#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // Week 1 lab "Hello, It's Me" — greet the user by name.
    string name = get_string("What's your name? ");
    printf("hello, %s\n", name);
    return 0;
}
